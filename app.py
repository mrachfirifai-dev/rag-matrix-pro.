import streamlit as st
import streamlit.components.v1 as components
import networkx as nx
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
import requests
import os
import base64
import io
import math
from PIL import Image, ImageDraw

st.set_page_config(
    page_title="RAG Matrix Pro",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "page" not in st.session_state:
    st.session_state.page = "team"

if "theme_dark" not in st.session_state:
    st.session_state.theme_dark = False

def set_page(p):
    st.session_state.page = p

is_dark = st.session_state.theme_dark

if is_dark:
    bg_gradient = "linear-gradient(135deg, #0B1117 0%, #0F172A 55%, #09131B 100%)"
    bg_card = "rgba(19, 29, 39, 0.92)"
    bg_card_hover = "rgba(25, 39, 53, 0.98)"
    bg_input = "#0F172A"
    bg_arrow = "rgba(34, 211, 238, 0.14)"
    bg_pill = "rgba(34, 211, 238, 0.12)"
    border_card = "rgba(148, 163, 184, 0.18)"
    border_input = "rgba(34, 211, 238, 0.45)"
    text_primary = "#F1F5F9"
    text_secondary = "#94A3B8"
    divider_color = "rgba(148, 163, 184, 0.16)"
    plot_bg = "rgba(15, 23, 42, 0.65)"
    plot_grid = "rgba(148, 163, 184, 0.16)"
    plot_zero = "#CBD5E1"
    shadow_card = "0 10px 28px rgba(0, 0, 0, 0.38)"
    accent_color = "#22D3EE"
    accent_grad = "linear-gradient(135deg, #0E7490 0%, #0891B2 100%)"
    accent_grad_hover = "linear-gradient(135deg, #0891B2 0%, #06B6D4 100%)"
    btn_text_color = "#FFFFFF"
    route_line_color = "#22D3EE"
    col_vec_a = "#22D3EE"
    col_vec_b = "#94A3B8"
    col_vec_r = "#FFFFFF"
    fill_para = "rgba(34, 211, 238, 0.12)"
    popover_bg = "#131D27"
else:
    bg_gradient = "linear-gradient(135deg, #FFFFFF 0%, #F4FBFC 55%, #EAF7F9 100%)"
    bg_card = "rgba(255, 255, 255, 0.96)"
    bg_card_hover = "#FFFFFF"
    bg_input = "#FFFFFF"
    bg_arrow = "rgba(8, 145, 178, 0.08)"
    bg_pill = "rgba(8, 145, 178, 0.08)"
    border_card = "rgba(8, 145, 178, 0.16)"
    border_input = "rgba(8, 145, 178, 0.38)"
    text_primary = "#0F172A"
    text_secondary = "#475569"
    divider_color = "rgba(15, 23, 42, 0.08)"
    plot_bg = "#FFFFFF"
    plot_grid = "rgba(15, 23, 42, 0.08)"
    plot_zero = "#334155"
    shadow_card = "0 8px 24px rgba(8, 145, 178, 0.07)"
    accent_color = "#0891B2"
    accent_grad = "linear-gradient(135deg, #0891B2 0%, #06B6D4 100%)"
    accent_grad_hover = "linear-gradient(135deg, #0E7490 0%, #0891B2 100%)"
    btn_text_color = "#FFFFFF"
    route_line_color = "#0891B2"
    col_vec_a = "#0891B2"
    col_vec_b = "#64748B"
    col_vec_r = "#0F172A"
    fill_para = "rgba(8, 145, 178, 0.10)"
    popover_bg = "#FFFFFF"

CUSTOM_CSS = f"""
<style>
    html, body, [data-testid="stAppViewContainer"], .stApp {{
        background: {bg_gradient} !important;
        background-attachment: fixed !important;
        color: {text_primary} !important;
    }}

    /* Anti-Block & Anti-Copy */
    html, body, [data-testid="stAppViewContainer"], .stApp, .stApp *, iframe, .leaflet-container, .leaflet-container * {{
        -webkit-user-select: none !important;
        -moz-user-select: none !important;
        -ms-user-select: none !important;
        user-select: none !important;
        -webkit-touch-callout: none !important;
    }}
    ::selection, ::-moz-selection {{
        background: transparent !important;
        color: inherit !important;
    }}
    img {{
        -webkit-user-drag: none !important;
        pointer-events: none !important;
    }}
    input, textarea, select {{
        -webkit-user-select: auto !important;
        -moz-user-select: auto !important;
        -ms-user-select: auto !important;
        user-select: auto !important;
    }}

    [data-testid="stSidebar"], [data-testid="collapsedControl"] {{
        display: none !important;
    }}
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 0px !important;
    }}
    .block-container {{
        padding-top: 1.5rem;
        max-width: 1200px;
    }}

    h1, h2, h3, h4, p, span, label, [data-testid="stWidgetLabel"] p {{
        color: {text_primary} !important;
    }}
    [data-testid="stCaptionContainer"] p {{
        color: {text_secondary} !important;
    }}

    /* Selectbox */
    div[data-testid="stSelectbox"] {{
        background: transparent !important;
    }}
    div[data-testid="stSelectbox"] [data-baseweb="select"] {{
        background-color: {bg_input} !important;
        border: 1.5px solid {border_input} !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: none !important;
    }}
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div {{
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        padding: 0 0 0 14px !important;
        min-height: 40px !important;
        display: flex !important;
        align-items: stretch !important;
    }}
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:first-child {{
        background-color: transparent !important;
        border: none !important;
        padding: 0 8px 0 0 !important;
        display: flex !important;
        align-items: center !important;
        flex: 1 1 auto !important;
        color: {text_primary} !important;
    }}
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:last-child,
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:has(> svg) {{
        background-color: {bg_arrow} !important;
        border: none !important;
        border-left: 1px solid {border_input} !important;
        border-radius: 0 !important;
        padding: 0 12px !important;
        margin: 0 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        align-self: stretch !important;
        flex: 0 0 auto !important;
    }}
    div[data-testid="stSelectbox"] [data-baseweb="select"] span,
    div[data-testid="stSelectbox"] [data-baseweb="select"] input {{
        color: {text_primary} !important;
        background-color: transparent !important;
    }}
    div[data-testid="stSelectbox"] svg {{
        fill: {text_primary} !important;
        color: {text_primary} !important;
    }}

    /* Dropdown Popup */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] ul,
    div[data-baseweb="menu"],
    div[role="listbox"] {{
        background-color: {popover_bg} !important;
        border: 1px solid {border_card} !important;
        border-radius: 10px !important;
    }}
    div[data-baseweb="menu"] li,
    div[role="option"] {{
        color: {text_primary} !important;
        background-color: transparent !important;
    }}
    div[data-baseweb="menu"] li:hover,
    div[role="option"]:hover,
    div[role="option"][aria-selected="true"] {{
        background-color: {bg_pill} !important;
        color: {text_primary} !important;
    }}

    /* Input angka & teks */
    div[data-testid="stNumberInputContainer"] {{
        background-color: {bg_input} !important;
        border: 1.5px solid {border_input} !important;
        border-radius: 12px !important;
        overflow: hidden !important;
    }}
    div[data-baseweb="base-input"],
    div[data-baseweb="input"] > div,
    input[type="number"],
    input[type="text"] {{
        background-color: transparent !important;
        color: {text_primary} !important;
        border: none !important;
        box-shadow: none !important;
    }}
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {{
        background-color: {bg_arrow} !important;
        color: {text_primary} !important;
        border: none !important;
        border-left: 1px solid {border_input} !important;
    }}
    button[data-testid="stNumberInputStepDown"]:hover,
    button[data-testid="stNumberInputStepUp"]:hover {{
        background-color: {bg_pill} !important;
    }}

    /* Radio Button */
    div[role="radiogroup"] label div[aria-checked="true"] > div:first-child {{
        background-color: {accent_color} !important;
        border-color: {accent_color} !important;
    }}
    div[role="radiogroup"] label div[aria-checked="false"] > div:first-child {{
        border-color: {accent_color} !important;
    }}

    /* Tabel Coordinate Matrix */
    div[data-testid="stTable"] table {{
        background-color: {bg_input} !important;
        color: {text_primary} !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        border: 1px solid {border_card} !important;
    }}
    div[data-testid="stTable"] th {{
        background-color: {bg_pill} !important;
        color: {text_primary} !important;
        border-bottom: 1px solid {border_card} !important;
        font-weight: 800 !important;
    }}
    div[data-testid="stTable"] td {{
        color: {text_primary} !important;
        border-bottom: 1px solid {divider_color} !important;
    }}

    /* File Uploader (otomatis ikut Light / Dark mode) */
    [data-testid="stFileUploader"] {{
        background: transparent !important;
    }}
    [data-testid="stFileUploaderDropzone"] {{
        background-color: {bg_input} !important;
        border: 1.5px dashed {border_input} !important;
        border-radius: 12px !important;
        color: {text_primary} !important;
    }}
    [data-testid="stFileUploaderDropzone"] span,
    [data-testid="stFileUploaderDropzone"] small,
    [data-testid="stFileUploaderDropzone"] div,
    [data-testid="stFileUploaderDropzone"] p {{
        color: {text_secondary} !important;
    }}
    [data-testid="stFileUploaderDropzone"] button {{
        background-color: {bg_pill} !important;
        color: {text_primary} !important;
        border: 1px solid {border_input} !important;
        border-radius: 8px !important;
    }}
    [data-testid="stFileUploaderDropzone"] button:hover {{
        background-color: {bg_arrow} !important;
        border-color: {accent_color} !important;
    }}
    [data-testid="stFileUploaderDropzone"] svg {{
        fill: {accent_color} !important;
        color: {accent_color} !important;
    }}

    /* Step badge & result highlight box */
    .calc-step-label {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-size: 0.92rem;
        font-weight: 800;
        color: {text_primary};
        margin-top: 14px;
        margin-bottom: 6px;
    }}
    .calc-step-num {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 22px;
        height: 22px;
        border-radius: 50%;
        background: {accent_color};
        color: #FFFFFF !important;
        font-size: 0.75rem;
        font-weight: 800;
    }}
    .result-box {{
        background: {bg_pill};
        border: 1.5px solid {border_input};
        border-radius: 14px;
        padding: 14px 18px;
        margin: 8px 0 12px 0;
        text-align: center;
    }}
    .interp-box {{
        background: {bg_input};
        border-left: 3.5px solid {accent_color};
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 0.88rem;
        color: {text_secondary};
        line-height: 1.55;
    }}
    .go-further-title {{
        font-size: 1.05rem;
        font-weight: 800;
        color: {text_primary};
        margin-bottom: 12px;
        padding-bottom: 6px;
        border-bottom: 3px solid {accent_color};
        display: inline-block;
    }}

    /* Expander */
    div[data-testid="stExpander"] {{
        background: {bg_card} !important;
        border: 1px solid {border_card} !important;
        border-radius: 14px !important;
        overflow: hidden !important;
    }}
    div[data-testid="stExpander"] summary p {{
        font-weight: 700 !important;
        color: {text_primary} !important;
    }}

    /* Animasi */
    @keyframes fadeInUp {{
        0% {{ opacity: 0; transform: translateY(20px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}
    .smooth-fade {{ animation: fadeInUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
    .delay-1 {{ opacity: 0; animation: fadeInUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.08s forwards; }}
    .delay-2 {{ opacity: 0; animation: fadeInUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.16s forwards; }}

    /* Tombol Aksi & Download */
    div.stButton > button:not([kind="tertiary"]),
    div.stDownloadButton > button {{
        background: {accent_grad} !important;
        color: {btn_text_color} !important;
        border: none !important;
        border-radius: 999px !important;
        padding: 0.55rem 1.2rem !important;
        font-weight: 700 !important;
        font-size: 0.85rem !important;
        width: 100% !important;
        box-shadow: 0 6px 16px rgba(8, 145, 178, 0.22) !important;
        transition: all 0.25s ease !important;
    }}
    div.stButton > button:not([kind="tertiary"]):hover,
    div.stDownloadButton > button:hover {{
        background: {accent_grad_hover} !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 22px rgba(8, 145, 178, 0.32) !important;
    }}
    div.stButton > button:not([kind="tertiary"]) p,
    div.stDownloadButton > button p {{
        color: {btn_text_color} !important;
    }}

    /* Tombol Navbar */
    div.stButton > button[kind="tertiary"],
    div.stButton > button[kind="tertiary"] p,
    div.stButton > button[kind="tertiary"] span {{
        background: transparent !important;
        box-shadow: none !important;
        border: none !important;
        border-radius: 0 !important;
        color: {text_primary} !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        padding: 4px 2px !important;
        width: auto !important;
        margin: 0 auto !important;
    }}
    div.stButton > button[kind="tertiary"]:hover,
    div.stButton > button[kind="tertiary"]:hover p,
    div.stButton > button[kind="tertiary"]:hover span {{
        color: {accent_color} !important;
        background: transparent !important;
        transform: none !important;
        box-shadow: none !important;
    }}
    div.stButton > button[kind="tertiary"]:focus {{
        box-shadow: none !important;
        outline: none !important;
    }}

    /* Toggle Switch */
    [data-testid="stToggle"] {{
        padding-top: 3px;
        display: flex;
        justify-content: flex-end;
    }}
    [data-testid="stToggle"] label {{
        gap: 0.45rem !important;
        align-items: center !important;
        cursor: pointer !important;
    }}
    [data-testid="stToggle"] p {{
        font-size: 0.88rem !important;
        font-weight: 700 !important;
        color: {text_primary} !important;
    }}
    [data-testid="stToggle"] input:checked + div {{
        background: #0891B2 !important;
        border-color: rgba(255, 255, 255, 0.25) !important;
    }}

    /* Banner Atas */
    .top-banner {{
        background: {accent_grad};
        height: 40px;
        border-radius: 14px;
        margin-bottom: 24px;
        box-shadow: {shadow_card};
    }}

    /* Card */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: {bg_card} !important;
        border: 1px solid {border_card} !important;
        border-radius: 18px !important;
        padding: 20px 22px !important;
        box-shadow: {shadow_card} !important;
    }}
    .card-title {{
        font-size: 1.05rem;
        font-weight: 800;
        color: {text_primary};
        padding-bottom: 8px;
        margin-bottom: 14px;
        border-bottom: 2.5px solid {accent_color};
        display: inline-block;
    }}

    /* Feature Shortcut Cards */
    .feature-icon {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 42px;
        height: 42px;
        border-radius: 12px;
        background: {bg_pill};
        font-size: 1.25rem;
        margin-bottom: 12px;
        border: 1px solid {border_card};
    }}
    .feature-title {{
        font-size: 1.15rem;
        font-weight: 800;
        color: {text_primary};
        margin-bottom: 6px;
    }}
    .feature-desc {{
        font-size: 0.9rem;
        color: {text_secondary};
        line-height: 1.5;
        margin-bottom: 16px;
        min-height: 46px;
    }}

    /* Bento Grid */
    .bento-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 14px;
        margin-top: 12px;
        margin-bottom: 10px;
    }}
    @media (max-width: 900px) {{
        .bento-grid {{
            grid-template-columns: repeat(2, 1fr);
        }}
    }}
    .bento-item {{
        background: {bg_card};
        border: 1px solid {border_card};
        border-radius: 16px;
        padding: 16px 14px;
        box-shadow: {shadow_card};
        transition: transform 0.22s ease, border-color 0.22s ease, background 0.22s ease;
    }}
    .bento-item:hover {{
        transform: translateY(-4px);
        border-color: {accent_color};
        background: {bg_card_hover};
    }}
    .bento-icon {{
        font-size: 1.35rem;
        margin-bottom: 8px;
    }}
    .bento-title {{
        font-size: 0.92rem;
        font-weight: 800;
        color: {text_primary};
        margin-bottom: 4px;
    }}
    .bento-desc {{
        font-size: 0.78rem;
        color: {text_secondary};
        line-height: 1.4;
    }}

    /* Tabs */
    button[data-baseweb="tab"] p {{
        color: {text_secondary} !important;
        font-weight: 600 !important;
    }}
    button[data-baseweb="tab"][aria-selected="true"] p {{
        color: {text_primary} !important;
        font-weight: 800 !important;
    }}

    [data-testid="stMetricValue"] {{
        color: {text_primary} !important;
        font-weight: 800 !important;
    }}
    [data-testid="stMetricLabel"] p {{
        color: {text_secondary} !important;
    }}

    /* Card Profil Anggota */
    .profile-card {{
        background: {bg_card};
        border-radius: 18px;
        padding: 24px 20px;
        box-shadow: {shadow_card};
        border: 1px solid {border_card};
        height: 100%;
        text-align: center;
        transition: transform 0.3s ease, border-color 0.3s ease, background 0.3s ease;
    }}
    .profile-card:hover {{
        transform: translateY(-6px);
        border-color: {accent_color};
        background: {bg_card_hover};
    }}
    .profile-name {{
        font-size: 1.12rem;
        font-weight: 800;
        color: {text_primary};
        margin-top: 14px;
        margin-bottom: 4px;
        text-transform: uppercase;
    }}
    .profile-sid {{
        font-size: 0.88rem;
        font-weight: 600;
        color: {text_secondary};
        margin-bottom: 12px;
    }}
    .role-badge {{
        display: inline-block;
        background: {accent_grad};
        color: {btn_text_color};
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 16px;
    }}
    .contrib-box {{
        text-align: left;
        font-size: 0.86rem;
        color: {text_secondary};
        line-height: 1.55;
    }}
    .contrib-box b {{
        color: {text_primary};
    }}

    .footer {{
        text-align: center;
        color: {text_secondary};
        font-size: 0.8rem;
        margin-top: 48px;
        padding-top: 16px;
        border-top: 1px solid {divider_color};
    }}

    [data-testid="stAppViewContainer"],
    .stApp > div,
    section[data-testid="stMain"] * {{
        transition: none !important;
    }}
    div[data-stale="true"],
    [data-stale="true"] {{
        opacity: 1 !important;
        filter: none !important;
        transition: none !important;
    }}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

components.html(
    f"""
    <script>
        const BG_INPUT = "{bg_input}";
        const BG_ARROW = "{bg_arrow}";
        const BORDER_INPUT = "{border_input}";
        const TEXT_PRIMARY = "{text_primary}";

        function paintSelects(doc) {{
            if (!doc) return;
            doc.querySelectorAll('[data-testid="stSelectbox"]').forEach(box => {{
                box.style.setProperty('background', 'transparent', 'important');

                const target = box.querySelector('[data-baseweb="select"]')
                    || (box.querySelector('[role="combobox"]') ? box.querySelector('[role="combobox"]').closest('div') : null);
                if (!target) return;

                let p = target.parentElement;
                while (p && p !== box) {{
                    p.style.setProperty('background', 'transparent', 'important');
                    p.style.setProperty('border', 'none', 'important');
                    p.style.setProperty('box-shadow', 'none', 'important');
                    p = p.parentElement;
                }}

                target.style.setProperty('background', BG_INPUT, 'important');
                target.style.setProperty('background-color', BG_INPUT, 'important');
                target.style.setProperty('border', '1.5px solid ' + BORDER_INPUT, 'important');
                target.style.setProperty('border-radius', '12px', 'important');
                target.style.setProperty('overflow', 'hidden', 'important');
                target.style.setProperty('box-shadow', 'none', 'important');

                const row = target.firstElementChild;
                if (!row) return;

                row.style.setProperty('background', 'transparent', 'important');
                row.style.setProperty('border', 'none', 'important');
                row.style.setProperty('border-radius', '0', 'important');
                row.style.setProperty('box-shadow', 'none', 'important');
                row.style.setProperty('padding', '0 0 0 14px', 'important');
                row.style.setProperty('display', 'flex', 'important');
                row.style.setProperty('align-items', 'stretch', 'important');
                row.style.setProperty('min-height', '40px', 'important');

                const kids = Array.from(row.children);
                if (kids.length >= 2) {{
                    const valueWrap = kids[0];
                    const arrowWrap = kids[kids.length - 1];

                    valueWrap.style.setProperty('background', 'transparent', 'important');
                    valueWrap.style.setProperty('border', 'none', 'important');
                    valueWrap.style.setProperty('border-radius', '0', 'important');
                    valueWrap.style.setProperty('padding', '0 8px 0 0', 'important');
                    valueWrap.style.setProperty('display', 'flex', 'important');
                    valueWrap.style.setProperty('align-items', 'center', 'important');
                    valueWrap.style.setProperty('flex', '1 1 auto', 'important');

                    valueWrap.querySelectorAll('div, span, input').forEach(el => {{
                        el.style.setProperty('background', 'transparent', 'important');
                        el.style.setProperty('border', 'none', 'important');
                        el.style.setProperty('color', TEXT_PRIMARY, 'important');
                    }});

                    arrowWrap.style.setProperty('background', BG_ARROW, 'important');
                    arrowWrap.style.setProperty('background-color', BG_ARROW, 'important');
                    arrowWrap.style.setProperty('border', 'none', 'important');
                    arrowWrap.style.setProperty('border-left', '1px solid ' + BORDER_INPUT, 'important');
                    arrowWrap.style.setProperty('border-radius', '0', 'important');
                    arrowWrap.style.setProperty('padding', '0 12px', 'important');
                    arrowWrap.style.setProperty('margin', '0', 'important');
                    arrowWrap.style.setProperty('display', 'flex', 'important');
                    arrowWrap.style.setProperty('align-items', 'center', 'important');
                    arrowWrap.style.setProperty('justify-content', 'center', 'important');
                    arrowWrap.style.setProperty('align-self', 'stretch', 'important');
                    arrowWrap.style.setProperty('flex', '0 0 auto', 'important');
                }}

                target.querySelectorAll('svg').forEach(svg => {{
                    svg.style.setProperty('fill', TEXT_PRIMARY, 'important');
                    svg.style.setProperty('color', TEXT_PRIMARY, 'important');
                }});
            }});
        }}

        function lockElement(doc) {{
            if (!doc) return;
            const styleId = 'anti-block-style';
            if (!doc.getElementById(styleId)) {{
                const style = doc.createElement('style');
                style.id = styleId;
                style.innerHTML = `
                    *, *::before, *::after {{
                        -webkit-user-select: none !important;
                        -moz-user-select: none !important;
                        -ms-user-select: none !important;
                        user-select: none !important;
                    }}
                    ::selection, ::-moz-selection {{
                        background: transparent !important;
                    }}
                    input, textarea, select {{
                        -webkit-user-select: text !important;
                        user-select: text !important;
                    }}
                `;
                doc.head.appendChild(style);
            }}
            doc.addEventListener('selectstart', function(e) {{
                if (!['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) {{
                    e.preventDefault();
                }}
            }}, true);
            doc.addEventListener('copy', function(e) {{ e.preventDefault(); }}, true);
            doc.addEventListener('dragstart', function(e) {{ e.preventDefault(); }}, true);
        }}

        const parentDoc = window.parent.document;
        lockElement(parentDoc);
        paintSelects(parentDoc);

        const obs = new MutationObserver(() => paintSelects(parentDoc));
        obs.observe(parentDoc.body, {{ childList: true, subtree: true }});

        setInterval(() => {{
            paintSelects(parentDoc);
            parentDoc.querySelectorAll('iframe').forEach(frame => {{
                try {{
                    lockElement(frame.contentDocument || frame.contentWindow.document);
                }} catch (e) {{}}
            }});
        }}, 250);
    </script>
    """,
    height=0,
    width=0,
)

nav_brand, nav_space, nav_1, nav_2, nav_3, nav_4, nav_theme = st.columns([2.5, 0.7, 1.15, 1.15, 1.35, 1.05, 1.05])

with nav_brand:
    st.markdown(
        f'<div style="font-size:1.35rem; font-weight:900; color:{text_primary}; padding-top:4px; letter-spacing:0.5px;">'
        '🌐 RAG MATRIX PRO'
        '</div>',
        unsafe_allow_html=True
    )

with nav_1:
    st.button("Team Profiles", type="tertiary", on_click=set_page, args=("team",))
    if st.session_state.page == "team":
        st.markdown(f'<div style="height:2.5px; background:{accent_color}; width:85%; margin:-8px auto 0 auto; border-radius:2px;"></div>', unsafe_allow_html=True)

with nav_2:
    st.button("Graph Matrix", type="tertiary", on_click=set_page, args=("graph",))
    if st.session_state.page == "graph":
        st.markdown(f'<div style="height:2.5px; background:{accent_color}; width:85%; margin:-8px auto 0 auto; border-radius:2px;"></div>', unsafe_allow_html=True)

with nav_3:
    st.button("Transformations", type="tertiary", on_click=set_page, args=("transform",))
    if st.session_state.page == "transform":
        st.markdown(f'<div style="height:2.5px; background:{accent_color}; width:85%; margin:-8px auto 0 auto; border-radius:2px;"></div>', unsafe_allow_html=True)

with nav_4:
    st.button("Java Route", type="tertiary", on_click=set_page, args=("route",))
    if st.session_state.page == "route":
        st.markdown(f'<div style="height:2.5px; background:{accent_color}; width:80%; margin:-8px auto 0 auto; border-radius:2px;"></div>', unsafe_allow_html=True)

with nav_theme:
    st.toggle(
        "🌙" if is_dark else "☀️",
        key="theme_dark"
    )

st.markdown(f'<hr style="margin-top:8px; margin-bottom:20px; border:0; border-top:1px solid {divider_color};">', unsafe_allow_html=True)

current_page = st.session_state.page

def get_image_html(image_path, fallback_initials):
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        return f'<img src="data:image/jpeg;base64,{encoded}" style="width:140px; height:170px; object-fit:cover; border-radius:12px; border:1px solid {border_card}; box-shadow:0 6px 16px rgba(0,0,0,0.18);" draggable="false">'
    else:
        return (
            f'<div style="width:140px; height:170px; margin:0 auto; border-radius:12px; '
            f'background:{accent_grad}; color:{btn_text_color}; display:flex; '
            f'align-items:center; justify-content:center; font-size:2.5rem; font-weight:bold; '
            f'box-shadow:0 6px 16px rgba(8, 145, 178, 0.22);">'
            f'{fallback_initials}'
            f'</div>'
        )

def render_footer():
    footer_html = (
        '<div class="footer smooth-fade">'
        '🌐 <b>RAG MATRIX PRO</b> - FINAL PROJECT © 2026 | '
        'COMPREHENSIVE GRAPH ANALYSIS &amp; JAVA ROUTE PLANNING | '
        'DEVELOPED WITH STREAMLIT &amp; NETWORKX'
        '</div>'
    )
    st.markdown(footer_html, unsafe_allow_html=True)

def create_demo_image(size=360):
    """Membuat gambar demo geometris jika user belum upload gambar."""
    img = Image.new("RGBA", (size, size), (244, 251, 252, 255))
    draw = ImageDraw.Draw(img)
    step = 40
    for i in range(0, size, step):
        draw.line([(i, 0), (i, size)], fill=(203, 213, 225, 255), width=1)
        draw.line([(0, i), (size, i)], fill=(203, 213, 225, 255), width=1)
    draw.rectangle([30, 30, size - 30, size - 30], outline=(8, 145, 178, 255), width=6)
    draw.polygon([(size // 2, 70), (size - 80, size - 90), (80, size - 90)], fill=(6, 182, 212, 210), outline=(15, 23, 42, 255))
    draw.ellipse([size // 2 - 42, size // 2 - 10, size // 2 + 42, size // 2 + 74], fill=(15, 23, 42, 230))
    return img

def fmt_num(v):
    return f"{v:.2f}".rstrip("0").rstrip(".") if abs(v - round(v)) > 1e-9 else f"{int(round(v))}"

def generate_vector_pdf(operation, dimension, a_vec, b_vec, scalar_k, formula_text, explain_steps, result_lines, interp_text):
    """Generate structured PDF report matching academic lab layout (requires fpdf2 & matplotlib)."""
    try:
        from fpdf import FPDF
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import tempfile
        from datetime import datetime
    except ImportError:
        return None, "Install library dengan: `pip install fpdf2 matplotlib` (lalu tambahkan ke `requirements.txt`)."

    def safe_txt(s):
        return (
            str(s)
            .replace("·", ".")
            .replace("×", "x")
            .replace("≤", "<=")
            .replace("≥", ">=")
            .replace("⊥", "_perp")
            .replace("θ", "theta")
            .replace("°", " deg")
            .replace("²", "^2")
            .replace("—", "-")
            .encode("latin-1", "replace")
            .decode("latin-1")
        )

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Helvetica", "B", 19)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 10, safe_txt(f"{operation}: Calculation and Graph"), ln=True)

    timestamp = datetime.now().strftime("%d %B %Y, %H:%M")
    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(0, 6, safe_txt(f"RAG Matrix Pro · Interactive Vector & Graph Laboratory · {timestamp}"), ln=True)

    pdf.ln(2)
    pdf.set_draw_color(8, 145, 178)
    pdf.set_line_width(0.6)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)

    def section_header(title):
        pdf.set_font("Helvetica", "B", 11.5)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(0, 7, safe_txt(title), ln=True)
        pdf.ln(0.5)

    section_header("Input")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(51, 65, 85)
    pdf.cell(0, 5.5, safe_txt(f"Vector A = ({', '.join(fmt_num(x) for x in a_vec)})"), ln=True)
    if operation != "Scalar Multiplication":
        pdf.cell(0, 5.5, safe_txt(f"Vector B = ({', '.join(fmt_num(x) for x in b_vec)})"), ln=True)
    if operation == "Scalar Multiplication":
        pdf.cell(0, 5.5, safe_txt(f"Scalar k = {fmt_num(scalar_k)}"), ln=True)
    pdf.ln(4)

    section_header("Formula")
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(15, 23, 42)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 6, safe_txt(formula_text))
    pdf.ln(4)

    section_header("Step-by-step calculation")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(51, 65, 85)
    for idx, step in enumerate(explain_steps, 1):
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(pdf.epw, 6, safe_txt(f"{idx}. {step}"))
        pdf.ln(0.5)
    pdf.ln(3)

    section_header("Result")
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(8, 145, 178)
    for rline in result_lines:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(pdf.epw, 6, safe_txt(rline))
    pdf.ln(4)

    section_header("Interpretation")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(51, 65, 85)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 5.8, safe_txt(interp_text))
    pdf.ln(5)

    fig, ax = plt.subplots(figsize=(5.6, 3.6), dpi=130)
    ax.axhline(0, color="#64748B", linewidth=1)
    ax.axvline(0, color="#64748B", linewidth=1)
    ax.grid(True, linestyle="--", alpha=0.35)

    ax.quiver(0, 0, a_vec[0], a_vec[1], angles="xy", scale_units="xy", scale=1, color="#0891B2", label="Vector A")
    if operation != "Scalar Multiplication":
        ax.quiver(0, 0, b_vec[0], b_vec[1], angles="xy", scale_units="xy", scale=1, color="#64748B", label="Vector B")

    pts_x = [0, a_vec[0], b_vec[0]]
    pts_y = [0, a_vec[1], b_vec[1]]

    if operation == "Vector Addition":
        rx, ry = a_vec[0] + b_vec[0], a_vec[1] + b_vec[1]
        ax.quiver(0, 0, rx, ry, angles="xy", scale_units="xy", scale=1, color="#0F172A", label="A + B")
        pts_x.append(rx); pts_y.append(ry)
    elif operation == "Vector Subtraction":
        rx, ry = a_vec[0] - b_vec[0], a_vec[1] - b_vec[1]
        ax.quiver(0, 0, rx, ry, angles="xy", scale_units="xy", scale=1, color="#0F172A", label="A - B")
        pts_x.append(rx); pts_y.append(ry)
    elif operation == "Scalar Multiplication":
        rx, ry = scalar_k * a_vec[0], scalar_k * a_vec[1]
        ax.quiver(0, 0, rx, ry, angles="xy", scale_units="xy", scale=1, color="#0F172A", label="kA")
        pts_x.append(rx); pts_y.append(ry)
    elif operation == "Vector Projection":
        b_dot_b = b_vec[0]**2 + b_vec[1]**2
        if b_dot_b > 1e-12:
            scale = (a_vec[0]*b_vec[0] + a_vec[1]*b_vec[1]) / b_dot_b
            px, py = scale * b_vec[0], scale * b_vec[1]
            ax.quiver(0, 0, px, py, angles="xy", scale_units="xy", scale=1, color="#0F172A", label="proj_B(A)")
            ax.plot([a_vec[0], px], [a_vec[1], py], linestyle=":", color="#0891B2")
            pts_x.append(px); pts_y.append(py)

    pad = 1.5
    ax.set_xlim(min(pts_x) - pad, max(pts_x) + pad)
    ax.set_ylim(min(pts_y) - pad, max(pts_y) + pad)
    ax.set_title(f"{operation} (X-Y Projection)" if dimension == "3D" else operation, fontsize=11, color="#0F172A")
    ax.legend(loc="best", fontsize=8)
    fig.tight_layout()

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
            tmp_path = tmp.name
        fig.savefig(tmp_path, format="png")
        plt.close(fig)
        pdf.image(tmp_path, x=25, w=155)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)

    out = pdf.output()
    return (out.encode("latin-1") if isinstance(out, str) else bytes(out)), None

def build_vector_plot_2d(ax_val, ay_val, bx_val, by_val, operation, scalar_k=2.0):
    fig = go.Figure()

    if operation == "Vector Addition":
        rx, ry = ax_val + bx_val, ay_val + by_val
        res_label = f"A + B = ({rx:.2f}, {ry:.2f})"
        short_res = f"A+B ({rx:.1f}, {ry:.1f})"

        fig.add_trace(go.Scatter(
            x=[0, ax_val, rx, bx_val, 0],
            y=[0, ay_val, ry, by_val, 0],
            fill="toself",
            fillcolor=fill_para,
            line=dict(color="rgba(0,0,0,0)"),
            hoverinfo="skip",
            name="Parallelogram"
        ))
        fig.add_trace(go.Scatter(
            x=[bx_val, rx], y=[by_val, ry],
            mode="lines", line=dict(color=col_vec_a, width=2, dash="dot"),
            name="A shifted to head of B", hoverinfo="skip"
        ))
        fig.add_trace(go.Scatter(
            x=[ax_val, rx], y=[ay_val, ry],
            mode="lines", line=dict(color=col_vec_b, width=2, dash="dot"),
            name="B shifted to head of A", hoverinfo="skip"
        ))
        fig.add_trace(go.Scatter(
            x=[0, rx], y=[0, ry],
            mode="lines+markers+text",
            line=dict(color=col_vec_r, width=4.5),
            marker=dict(size=10, color=col_vec_r, symbol="diamond", line=dict(width=1.5, color="#FFFFFF")),
            text=["", short_res], textposition="top right",
            textfont=dict(color=col_vec_r, size=12, family="Arial Black"),
            name=res_label
        ))

    elif operation == "Vector Subtraction":
        rx, ry = ax_val - bx_val, ay_val - by_val
        fig.add_trace(go.Scatter(
            x=[0, rx], y=[0, ry],
            mode="lines+markers+text",
            line=dict(color=col_vec_r, width=4.5),
            marker=dict(size=10, color=col_vec_r, symbol="diamond", line=dict(width=1.5, color="#FFFFFF")),
            text=["", f"A-B ({rx:.1f}, {ry:.1f})"], textposition="top right",
            textfont=dict(color=col_vec_r, size=12, family="Arial Black"),
            name=f"A - B = ({rx:.2f}, {ry:.2f})"
        ))

    elif operation == "Scalar Multiplication":
        rx, ry = scalar_k * ax_val, scalar_k * ay_val
        fig.add_trace(go.Scatter(
            x=[0, rx], y=[0, ry],
            mode="lines+markers+text",
            line=dict(color=col_vec_r, width=4.5),
            marker=dict(size=10, color=col_vec_r, symbol="diamond", line=dict(width=1.5, color="#FFFFFF")),
            text=["", f"{fmt_num(scalar_k)}A ({rx:.1f}, {ry:.1f})"], textposition="top right",
            textfont=dict(color=col_vec_r, size=12, family="Arial Black"),
            name=f"{fmt_num(scalar_k)}A = ({rx:.2f}, {ry:.2f})"
        ))

    elif operation == "Vector Projection":
        b_sq = bx_val**2 + by_val**2
        if b_sq > 1e-12:
            sc = (ax_val * bx_val + ay_val * by_val) / b_sq
            px, py = sc * bx_val, sc * by_val
            fig.add_trace(go.Scatter(
                x=[ax_val, px], y=[ay_val, py],
                mode="lines", line=dict(color=col_vec_a, width=2, dash="dot"),
                name="Orthogonal drop", hoverinfo="skip"
            ))
            fig.add_trace(go.Scatter(
                x=[0, px], y=[0, py],
                mode="lines+markers+text",
                line=dict(color=col_vec_r, width=4.5),
                marker=dict(size=10, color=col_vec_r, symbol="diamond", line=dict(width=1.5, color="#FFFFFF")),
                text=["", f"proj ({px:.1f}, {py:.1f})"], textposition="bottom right",
                textfont=dict(color=col_vec_r, size=12, family="Arial Black"),
                name=f"proj_B(A) = ({px:.2f}, {py:.2f})"
            ))

    # Vector A
    fig.add_trace(go.Scatter(
        x=[0, ax_val], y=[0, ay_val],
        mode="lines+markers+text",
        line=dict(color=col_vec_a, width=3.5),
        marker=dict(size=9, color=col_vec_a, symbol="circle", line=dict(width=1.5, color="#FFFFFF")),
        text=["", f"A ({ax_val:.1f}, {ay_val:.1f})"],
        textposition="bottom right",
        textfont=dict(color=col_vec_a, size=12, family="Arial Black"),
        name=f"A = ({ax_val:.2f}, {ay_val:.2f})"
    ))

    # Vector B
    if operation != "Scalar Multiplication":
        fig.add_trace(go.Scatter(
            x=[0, bx_val], y=[0, by_val],
            mode="lines+markers+text",
            line=dict(color=col_vec_b, width=3.5),
            marker=dict(size=9, color=col_vec_b, symbol="circle", line=dict(width=1.5, color="#FFFFFF")),
            text=["", f"B ({bx_val:.1f}, {by_val:.1f})"],
            textposition="top left",
            textfont=dict(color=col_vec_b, size=12, family="Arial Black"),
            name=f"B = ({bx_val:.2f}, {by_val:.2f})"
        ))

    all_x = [0, ax_val, bx_val, ax_val + bx_val, ax_val - bx_val, scalar_k * ax_val]
    all_y = [0, ay_val, by_val, ay_val + by_val, ay_val - by_val, scalar_k * ay_val]
    min_x, max_x = min(all_x) - 1.5, max(all_x) + 1.5
    min_y, max_y = min(all_y) - 1.5, max(all_y) + 1.5

    fig.update_layout(
        xaxis=dict(
            title=dict(text="x-axis", font=dict(color=text_primary, size=13)),
            range=[min_x, max_x],
            showgrid=True, gridcolor=plot_grid,
            zeroline=True, zerolinecolor=plot_zero, zerolinewidth=2,
            tickfont=dict(color=text_secondary)
        ),
        yaxis=dict(
            title=dict(text="y-axis", font=dict(color=text_primary, size=13)),
            range=[min_y, max_y],
            showgrid=True, gridcolor=plot_grid,
            zeroline=True, zerolinecolor=plot_zero, zerolinewidth=2,
            tickfont=dict(color=text_secondary)
        ),
        showlegend=True,
        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5, font=dict(color=text_primary, size=11)),
        margin=dict(l=40, r=20, t=20, b=80),
        plot_bgcolor=plot_bg, paper_bgcolor="rgba(0,0,0,0)",
        height=440, hovermode="closest"
    )
    return fig

def build_vector_plot_3d(ax_val, ay_val, az_val, bx_val, by_val, bz_val, operation, scalar_k=2.0):
    fig = go.Figure()

    scene_bg = "#0F172A" if is_dark else "#FFFFFF"
    scene_grid = "rgba(148, 163, 184, 0.24)" if is_dark else "rgba(15, 23, 42, 0.16)"
    scene_line = "rgba(148, 163, 184, 0.65)" if is_dark else "rgba(15, 23, 42, 0.45)"
    scene_zero = "#CBD5E1" if is_dark else "#0F172A"

    label_a_color = "#22D3EE" if is_dark else "#0891B2"
    label_b_color = "#94A3B8" if is_dark else "#64748B"
    label_r_color = "#FFFFFF" if is_dark else "#0F172A"

    if operation == "Vector Addition":
        rx, ry, rz = ax_val + bx_val, ay_val + by_val, az_val + bz_val
        fig.add_trace(go.Scatter3d(
            x=[ax_val, rx], y=[ay_val, ry], z=[az_val, rz],
            mode="lines", line=dict(color=label_b_color, width=4, dash="dash"),
            name="B shifted", hoverinfo="skip"
        ))
        fig.add_trace(go.Scatter3d(
            x=[bx_val, rx], y=[by_val, ry], z=[bz_val, rz],
            mode="lines", line=dict(color=label_a_color, width=4, dash="dash"),
            name="A shifted", hoverinfo="skip"
        ))
        fig.add_trace(go.Scatter3d(
            x=[0, rx], y=[0, ry], z=[0, rz],
            mode="lines+markers+text",
            line=dict(color=label_r_color, width=8),
            marker=dict(size=7, color=label_r_color, symbol="diamond"),
            text=["", f"A+B ({rx:.1f}, {ry:.1f}, {rz:.1f})"],
            textposition="top center",
            textfont=dict(color=label_r_color, size=12, family="Arial Black"),
            name=f"A + B = ({rx:.1f}, {ry:.1f}, {rz:.1f})"
        ))

    elif operation == "Vector Subtraction":
        rx, ry, rz = ax_val - bx_val, ay_val - by_val, az_val - bz_val
        fig.add_trace(go.Scatter3d(
            x=[0, rx], y=[0, ry], z=[0, rz],
            mode="lines+markers+text",
            line=dict(color=label_r_color, width=8),
            marker=dict(size=7, color=label_r_color, symbol="diamond"),
            text=["", f"A-B ({rx:.1f}, {ry:.1f}, {rz:.1f})"],
            textposition="top center",
            textfont=dict(color=label_r_color, size=12, family="Arial Black"),
            name=f"A - B = ({rx:.1f}, {ry:.1f}, {rz:.1f})"
        ))

    elif operation == "Scalar Multiplication":
        rx, ry, rz = scalar_k * ax_val, scalar_k * ay_val, scalar_k * az_val
        fig.add_trace(go.Scatter3d(
            x=[0, rx], y=[0, ry], z=[0, rz],
            mode="lines+markers+text",
            line=dict(color=label_r_color, width=8),
            marker=dict(size=7, color=label_r_color, symbol="diamond"),
            text=["", f"{fmt_num(scalar_k)}A ({rx:.1f}, {ry:.1f}, {rz:.1f})"],
            textposition="top center",
            textfont=dict(color=label_r_color, size=12, family="Arial Black"),
            name=f"{fmt_num(scalar_k)}A = ({rx:.1f}, {ry:.1f}, {rz:.1f})"
        ))

    elif operation == "Cross Product":
        a_arr = np.array([ax_val, ay_val, az_val])
        b_arr = np.array([bx_val, by_val, bz_val])
        rx, ry, rz = np.cross(a_arr, b_arr)
        fig.add_trace(go.Scatter3d(
            x=[0, rx], y=[0, ry], z=[0, rz],
            mode="lines+markers+text",
            line=dict(color=label_r_color, width=8),
            marker=dict(size=7, color=label_r_color, symbol="diamond"),
            text=["", f"A×B ({rx:.1f}, {ry:.1f}, {rz:.1f})"],
            textposition="top center",
            textfont=dict(color=label_r_color, size=12, family="Arial Black"),
            name=f"A × B = ({rx:.1f}, {ry:.1f}, {rz:.1f})"
        ))

    elif operation == "Vector Projection":
        b_sq = bx_val**2 + by_val**2 + bz_val**2
        if b_sq > 1e-12:
            sc = (ax_val * bx_val + ay_val * by_val + az_val * bz_val) / b_sq
            px, py, pz = sc * bx_val, sc * by_val, sc * bz_val
            fig.add_trace(go.Scatter3d(
                x=[ax_val, px], y=[ay_val, py], z=[az_val, pz],
                mode="lines", line=dict(color=label_a_color, width=4, dash="dash"),
                name="Orthogonal drop", hoverinfo="skip"
            ))
            fig.add_trace(go.Scatter3d(
                x=[0, px], y=[0, py], z=[0, pz],
                mode="lines+markers+text",
                line=dict(color=label_r_color, width=8),
                marker=dict(size=7, color=label_r_color, symbol="diamond"),
                text=["", f"proj ({px:.1f}, {py:.1f}, {pz:.1f})"],
                textposition="top center",
                textfont=dict(color=label_r_color, size=12, family="Arial Black"),
                name=f"proj_B(A) = ({px:.1f}, {py:.1f}, {pz:.1f})"
            ))

    # Vector A
    fig.add_trace(go.Scatter3d(
        x=[0, ax_val], y=[0, ay_val], z=[0, az_val],
        mode="lines+markers+text",
        line=dict(color=label_a_color, width=7),
        marker=dict(size=6, color=label_a_color),
        text=["", f"A ({ax_val:.1f}, {ay_val:.1f}, {az_val:.1f})"],
        textposition="top center",
        textfont=dict(color=label_a_color, size=12, family="Arial Black"),
        name=f"A = ({ax_val:.1f}, {ay_val:.1f}, {az_val:.1f})"
    ))

    # Vector B
    if operation != "Scalar Multiplication":
        fig.add_trace(go.Scatter3d(
            x=[0, bx_val], y=[0, by_val], z=[0, bz_val],
            mode="lines+markers+text",
            line=dict(color=label_b_color, width=7),
            marker=dict(size=6, color=label_b_color),
            text=["", f"B ({bx_val:.1f}, {by_val:.1f}, {bz_val:.1f})"],
            textposition="top center",
            textfont=dict(color=label_b_color, size=12, family="Arial Black"),
            name=f"B = ({bx_val:.1f}, {by_val:.1f}, {bz_val:.1f})"
        ))

    axis_common = dict(
        showbackground=True,
        backgroundcolor=scene_bg,
        gridcolor=scene_grid,
        gridwidth=2,
        linecolor=scene_line,
        linewidth=2,
        zeroline=True,
        zerolinecolor=scene_zero,
        zerolinewidth=3,
        color=text_primary,
        tickfont=dict(color=text_primary, size=10)
    )

    fig.update_layout(
        scene=dict(
            xaxis=dict(title="X", **axis_common),
            yaxis=dict(title="Y", **axis_common),
            zaxis=dict(title="Z", **axis_common),
            bgcolor="rgba(0,0,0,0)",
            camera=dict(eye=dict(x=1.65, y=1.65, z=1.25))
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.04,
            xanchor="center",
            x=0.5,
            font=dict(color=text_primary, size=11)
        ),
        margin=dict(l=0, r=0, t=20, b=45),
        height=490
    )
    return fig

if current_page == "team":
    st.markdown('<div class="top-banner smooth-fade"></div>', unsafe_allow_html=True)

    feat_c1, feat_c2 = st.columns(2, gap="large")
    with feat_c1:
        with st.container(border=True):
            st.markdown(
                '<div class="feature-icon">📐</div>'
                '<div class="feature-title">Graph &amp; Vector Matrix</div>'
                '<div class="feature-desc">Enter 2D (x, y) or 3D (x, y, z) coordinates and explore 8 vector operations with 4-step LaTeX calculations, step-by-step explanations, and PDF export.</div>',
                unsafe_allow_html=True
            )
            st.button("Open Graph Matrix", on_click=set_page, args=("graph",), key="btn_open_graph")

    with feat_c2:
        with st.container(border=True):
            st.markdown(
                '<div class="feature-icon">🗺️</div>'
                '<div class="feature-title">Java Island Route Planner</div>'
                '<div class="feature-desc">Select Province → City/Regency → District across 6 provinces in Java Island and find driving routes via OSRM API &amp; Folium map.</div>',
                unsafe_allow_html=True
            )
            st.button("Open Java Route", on_click=set_page, args=("route",), key="btn_open_route")

    st.markdown(
        f'<div class="smooth-fade" style="margin-top:24px; margin-bottom:28px;">'
        f'<div style="font-size:1.05rem; font-weight:800; color:{text_primary}; margin-bottom:4px;">Core Capabilities</div>'
        f'<div style="font-size:0.85rem; color:{text_secondary}; margin-bottom:14px;">Quick overview of the math &amp; routing tools inside RAG Matrix Pro</div>'
        f'<div class="bento-grid">'
        f'<div class="bento-item"><div class="bento-icon">➕</div><div class="bento-title">Add &amp; Subtract</div><div class="bento-desc">Head-to-tail, parallelogram rule &amp; component difference.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">✖️</div><div class="bento-title">Scalar, Dot &amp; Cross</div><div class="bento-desc">Scaling, scalar product &amp; 3D perpendicular vector.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">📏</div><div class="bento-title">Magnitude &amp; Angle</div><div class="bento-desc">Euclidean length, angle between vectors &amp; projection.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">📄</div><div class="bento-title">PDF Report Export</div><div class="bento-desc">Download calculations &amp; vector plot in one PDF.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">🔄</div><div class="bento-title">Transformations</div><div class="bento-desc">Rotation, scaling, reflection, shear &amp; translation.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">🛣️</div><div class="bento-title">OSRM Routing</div><div class="bento-desc">Real-world driving distance &amp; time estimate.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">🗺️</div><div class="bento-title">Interactive Map</div><div class="bento-desc">Dynamic Folium map with auto-zoom &amp; markers.</div></div>'
        f'<div class="bento-item"><div class="bento-icon">🌓</div><div class="bento-title">Dark / Light Mode</div><div class="bento-desc">Clean White &amp; Cyan theme with Obsidian Slate Dark Mode.</div></div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(f'<hr style="margin-top:10px; margin-bottom:28px; border:0; border-top:1px solid {divider_color};">', unsafe_allow_html=True)

    st.markdown(
        f'<div class="smooth-fade">'
        f'<h1 style="text-align:center; font-weight:900; color:{text_primary}; margin-bottom:4px;">TEAM MEMBER PROFILES</h1>'
        f'<h4 style="text-align:center; font-weight:500; color:{text_secondary}; margin-bottom:32px;">Meet the talented team behind RAG Matrix Pro</h4>'
        f'</div>',
        unsafe_allow_html=True
    )

    members = [
        {
            "name": "M RACHFI RIFA'I",
            "sid": "004202500034",
            "role": "Lead Full-Stack Developer & DevOps",
            "photo": "rachfi.jpg",
            "initials": "MR",
            "delay": "smooth-fade",
            "contributions": [
                "Designed and built the entire web application from scratch using Python and Streamlit.",
                "Implemented all mathematical engines (2D/3D vector calculations, 4-step LaTeX formulas, and geometric transformations).",
                "Integrated external APIs (OSRM routing, Nominatim geocoding, and Folium interactive maps).",
                "Crafted the dynamic UI/UX with responsive Light/Dark mode and custom CSS styling.",
                "Handled version control (GitHub), deployment to Streamlit Cloud, and PDF export functionality."
            ]
        },
        {
            "name": "ARINI SITI FADILLAH PURWANTO",
            "sid": "004202500079",
            "role": "Report, Documentation & Presenter",
            "photo": "arini.jpg",
            "initials": "AS",
            "delay": "delay-1",
            "contributions": [
                "Co-authored and formatted the final academic project report based on the web application.",
                "Documented system features, mathematical concepts, and user guide workflows.",
                "Conducted testing across all pages to verify calculation accuracy and UI consistency.",
                "Collaborated on building presentation slides covering project goals and methodologies.",
                "Co-presented the project to the lecturer and handled the Q&A session."
            ]
        },
        {
            "name": "GALANG YAHYHA RAMADHAN",
            "sid": "004202500120",
            "role": "Presenter, Report & Content Specialist",
            "photo": "galang.jpg",
            "initials": "GY",
            "delay": "delay-2",
            "contributions": [
                "Co-authored the final academic report and ensured alignment with course rubrics.",
                "Prepared the presentation deck explaining the application's architecture and features.",
                "Translated vector and transformation features into clear, easy-to-present points.",
                "Co-presented the project and conducted the live web demo for the lecturer.",
                "Collected feedback and assisted in finalizing all academic project deliverables."
            ]
        }
    ]

    cols = st.columns(3, gap="large")
    for col, m in zip(cols, members):
        with col:
            img_tag = get_image_html(m["photo"], m["initials"])
            items_html = "".join([f"<li>{c}</li>" for c in m["contributions"]])
            card_html = (
                f'<div class="profile-card {m["delay"]}">'
                f'{img_tag}'
                f'<div class="profile-name">{m["name"]}</div>'
                f'<div class="profile-sid">Student ID / SID: {m["sid"]}</div>'
                f'<div class="role-badge">{m["role"]}</div>'
                f'<div class="contrib-box">'
                f'<b>Contributions:</b>'
                f'<ul style="padding-left:18px; margin-top:6px;">{items_html}</ul>'
                f'</div>'
                f'</div>'
            )
            st.markdown(card_html, unsafe_allow_html=True)
    render_footer()

elif current_page == "graph":
    st.markdown('<div class="top-banner smooth-fade"></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="smooth-fade">'
        f'<h1 style="font-weight:900; color:{text_primary}; margin-bottom:4px;">📊 GRAPH &amp; VECTOR MATRIX</h1>'
        f'<p style="color:{text_secondary}; margin-bottom:20px;">Choose 2D or 3D, select an operation, enter the vector components, and inspect the interactive plot, 4-stage calculation, and PDF export.</p>'
        f'</div>',
        unsafe_allow_html=True
    )

    col_left, col_right = st.columns([1, 1.8], gap="large")

    with col_left:
        with st.container(border=True):
            st.markdown('<div class="card-title">Inputs</div>', unsafe_allow_html=True)
            dimension = st.radio("Dimension", ["2D", "3D"], horizontal=True)

            if dimension == "3D":
                op_list = [
                    "Vector Addition",
                    "Vector Subtraction",
                    "Scalar Multiplication",
                    "Dot Product",
                    "Cross Product",
                    "Vector Magnitude",
                    "Angle Between Two Vectors",
                    "Vector Projection",
                ]
            else:
                op_list = [
                    "Vector Addition",
                    "Vector Subtraction",
                    "Scalar Multiplication",
                    "Dot Product",
                    "Vector Magnitude",
                    "Angle Between Two Vectors",
                    "Vector Projection",
                ]

            operation = st.selectbox("Choose operation", op_list)

            op_captions = {
                "Vector Addition": "Adds matching components. Plotted head-to-tail with parallelogram guides.",
                "Vector Subtraction": "Subtracts Vector B from Vector A component by component.",
                "Scalar Multiplication": "Scales Vector A by scalar k, changing its length and (if k < 0) direction.",
                "Dot Product": "Multiplies matching components and sums them into a scalar.",
                "Cross Product": "Produces a 3D vector perpendicular to both Vector A and Vector B.",
                "Vector Magnitude": "Computes the Euclidean length (norm) of Vector A and Vector B.",
                "Angle Between Two Vectors": "Finds the angle θ between Vector A and Vector B using the dot product.",
                "Vector Projection": "Projects Vector A orthogonally onto the direction of Vector B.",
            }
            st.caption(op_captions[operation])

            st.markdown("**Vector A**")
            if dimension == "3D":
                ca1, ca2, ca3 = st.columns(3)
                with ca1: ax_val = st.number_input("x", value=3.0, step=0.5, key="ax")
                with ca2: ay_val = st.number_input("y", value=2.0, step=0.5, key="ay")
                with ca3: az_val = st.number_input("z", value=1.0, step=0.5, key="az")
            else:
                ca1, ca2 = st.columns(2)
                with ca1: ax_val = st.number_input("x", value=3.0, step=0.5, key="ax")
                with ca2: ay_val = st.number_input("y", value=2.0, step=0.5, key="ay")
                az_val = 0.0

            scalar_k = 2.0
            if operation == "Scalar Multiplication":
                scalar_k = st.number_input("Scalar (k)", value=2.0, step=0.5, key="scalar_k")
                bx_val, by_val, bz_val = 0.0, 0.0, 0.0
            else:
                st.markdown("**Vector B**")
                if dimension == "3D":
                    cb1, cb2, cb3 = st.columns(3)
                    with cb1: bx_val = st.number_input("x", value=1.0, step=0.5, key="bx")
                    with cb2: by_val = st.number_input("y", value=3.0, step=0.5, key="by")
                    with cb3: bz_val = st.number_input("z", value=2.0, step=0.5, key="bz")
                else:
                    cb1, cb2 = st.columns(2)
                    with cb1: bx_val = st.number_input("x", value=1.0, step=0.5, key="bx")
                    with cb2: by_val = st.number_input("y", value=3.0, step=0.5, key="by")
                    bz_val = 0.0

    a_vec = np.array([ax_val, ay_val, az_val]) if dimension == "3D" else np.array([ax_val, ay_val])
    b_vec = np.array([bx_val, by_val, bz_val]) if dimension == "3D" else np.array([bx_val, by_val])
    mag_a = float(np.linalg.norm(a_vec))
    mag_b = float(np.linalg.norm(b_vec))
    dot_ab = float(np.dot(a_vec, b_vec))

    with col_right:
        with st.container(border=True):
            plot_titles = {
                "Vector Addition": "A + B: head-to-tail and parallelogram rule",
                "Vector Subtraction": "A - B: vector subtraction",
                "Scalar Multiplication": f"{fmt_num(scalar_k)}A: scalar scaling",
                "Dot Product": "Vectors A & B (Dot Product)",
                "Cross Product": "3D View — A × B (Perpendicular Vector)",
                "Vector Magnitude": "Vectors A & B (Euclidean Magnitude)",
                "Angle Between Two Vectors": "Angle θ Between Vector A & Vector B",
                "Vector Projection": "Orthogonal Projection of A onto B",
            }
            prefix = "3D View — " if dimension == "3D" and operation != "Cross Product" else ""
            st.markdown(f'<div class="card-title">{prefix}{plot_titles[operation]}</div>', unsafe_allow_html=True)

            if dimension == "3D":
                fig = build_vector_plot_3d(ax_val, ay_val, az_val, bx_val, by_val, bz_val, operation, scalar_k)
            else:
                fig = build_vector_plot_2d(ax_val, ay_val, bx_val, by_val, operation, scalar_k)

            st.plotly_chart(fig, use_container_width=True)

    def col_tex(vals):
        inner = r" \\ ".join(fmt_num(v) for v in vals)
        return rf"\begin{{pmatrix}} {inner} \end{{pmatrix}}"

    if dimension == "3D":
        sym_add = r"\begin{pmatrix} a_1 + b_1 \\ a_2 + b_2 \\ a_3 + b_3 \end{pmatrix}"
        sym_sub = r"\begin{pmatrix} a_1 - b_1 \\ a_2 - b_2 \\ a_3 - b_3 \end{pmatrix}"
        sym_sc  = r"\begin{pmatrix} k \cdot a_1 \\ k \cdot a_2 \\ k \cdot a_3 \end{pmatrix}"
        sym_dot = r"a_1 b_1 + a_2 b_2 + a_3 b_3"
        sym_mag = r"\sqrt{a_1^2 + a_2^2 + a_3^2}"
    else:
        sym_add = r"\begin{pmatrix} a_1 + b_1 \\ a_2 + b_2 \end{pmatrix}"
        sym_sub = r"\begin{pmatrix} a_1 - b_1 \\ a_2 - b_2 \end{pmatrix}"
        sym_sc  = r"\begin{pmatrix} k \cdot a_1 \\ k \cdot a_2 \end{pmatrix}"
        sym_dot = r"a_1 b_1 + a_2 b_2"
        sym_mag = r"\sqrt{a_1^2 + a_2^2}"

    formula_tex = ""
    num_tex = ""
    result_tex = ""
    interp_text = ""
    explain_steps = []
    pdf_lines = []

    if operation == "Vector Addition":
        res_v = a_vec + b_vec
        mag_r = float(np.linalg.norm(res_v))
        formula_tex = rf"\mathbf{{A}} + \mathbf{{B}} = {sym_add}"
        mid_rows = r" \\ ".join(f"{fmt_num(x)} + ({fmt_num(y)})" for x, y in zip(a_vec, b_vec))
        num_tex = rf"\mathbf{{A}} + \mathbf{{B}} = {col_tex(a_vec)} + {col_tex(b_vec)} = \begin{{pmatrix}} {mid_rows} \end{{pmatrix}} = {col_tex(res_v)}"
        result_tex = rf"\mathbf{{A}} + \mathbf{{B}} = {col_tex(res_v)}"
        interp_text = (
            f"Vector addition combines two displacements. Placing the tail of B at the head of A lands on "
            f"({', '.join(fmt_num(x) for x in res_v)}). Its length is |A + B| = {mag_r:.4f}, which satisfies "
            f"the triangle inequality |A + B| ≤ |A| + |B| = {mag_a + mag_b:.4f}."
        )
        explain_steps = [
            f"Write the vectors by components: A = ({', '.join(fmt_num(x) for x in a_vec)}) and B = ({', '.join(fmt_num(x) for x in b_vec)}).",
            f"Add the x-components: {fmt_num(a_vec[0])} + ({fmt_num(b_vec[0])}) = {fmt_num(res_v[0])}.",
            f"Add the y-components: {fmt_num(a_vec[1])} + ({fmt_num(b_vec[1])}) = {fmt_num(res_v[1])}.",
            (f"Add the z-components: {fmt_num(a_vec[2])} + ({fmt_num(b_vec[2])}) = {fmt_num(res_v[2])}." if dimension == "3D" else f"Combine the results into a single vector: A + B = ({fmt_num(res_v[0])}, {fmt_num(res_v[1])})."),
            f"Geometric check: walk along A from the origin, then along B. You finish at the far corner of the parallelogram spanned by A and B."
        ]
        pdf_lines = [
            f"Formula: A + B = (a_i + b_i)",
            f"Result: A + B = ({', '.join(fmt_num(x) for x in res_v)})",
            f"Magnitude |A + B| = {mag_r:.4f}",
            interp_text
        ]

    elif operation == "Vector Subtraction":
        res_v = a_vec - b_vec
        mag_r = float(np.linalg.norm(res_v))
        formula_tex = rf"\mathbf{{A}} - \mathbf{{B}} = {sym_sub}"
        mid_rows = r" \\ ".join(f"{fmt_num(x)} - ({fmt_num(y)})" for x, y in zip(a_vec, b_vec))
        num_tex = rf"\mathbf{{A}} - \mathbf{{B}} = {col_tex(a_vec)} - {col_tex(b_vec)} = \begin{{pmatrix}} {mid_rows} \end{{pmatrix}} = {col_tex(res_v)}"
        result_tex = rf"\mathbf{{A}} - \mathbf{{B}} = {col_tex(res_v)}"
        interp_text = (
            f"Vector subtraction gives the displacement from the head of B to the head of A. "
            f"The resulting vector has length |A - B| = {mag_r:.4f}."
        )
        explain_steps = [
            f"Write the vectors by components: A = ({', '.join(fmt_num(x) for x in a_vec)}) and B = ({', '.join(fmt_num(x) for x in b_vec)}).",
            f"Subtract the x-components: {fmt_num(a_vec[0])} - ({fmt_num(b_vec[0])}) = {fmt_num(res_v[0])}.",
            f"Subtract the y-components: {fmt_num(a_vec[1])} - ({fmt_num(b_vec[1])}) = {fmt_num(res_v[1])}.",
            (f"Subtract the z-components: {fmt_num(a_vec[2])} - ({fmt_num(b_vec[2])}) = {fmt_num(res_v[2])}." if dimension == "3D" else f"Combine the results: A - B = ({fmt_num(res_v[0])}, {fmt_num(res_v[1])})."),
            f"Geometric check: A - B is equivalent to A + (-B), pointing from the tip of B to the tip of A."
        ]
        pdf_lines = [
            f"Formula: A - B = (a_i - b_i)",
            f"Result: A - B = ({', '.join(fmt_num(x) for x in res_v)})",
            f"Magnitude |A - B| = {mag_r:.4f}",
            interp_text
        ]

    elif operation == "Scalar Multiplication":
        res_v = scalar_k * a_vec
        mag_r = float(np.linalg.norm(res_v))
        formula_tex = rf"k \cdot \mathbf{{A}} = {sym_sc}"
        mid_rows = r" \\ ".join(f"{fmt_num(scalar_k)} \cdot ({fmt_num(x)})" for x in a_vec)
        num_tex = rf"{fmt_num(scalar_k)} \cdot {col_tex(a_vec)} = \begin{{pmatrix}} {mid_rows} \end{{pmatrix}} = {col_tex(res_v)}"
        result_tex = rf"{fmt_num(scalar_k)}\mathbf{{A}} = {col_tex(res_v)}"
        dir_note = "opposite direction" if scalar_k < 0 else ("zero vector" if scalar_k == 0 else "same direction")
        interp_text = (
            f"Multiplying A by scalar k = {fmt_num(scalar_k)} scales its length from |A| = {mag_a:.4f} "
            f"to |kA| = {mag_r:.4f}, pointing in the {dir_note}."
        )
        explain_steps = [
            f"Identify Vector A = ({', '.join(fmt_num(x) for x in a_vec)}) and scalar k = {fmt_num(scalar_k)}.",
            f"Multiply x-component: {fmt_num(scalar_k)} × ({fmt_num(a_vec[0])}) = {fmt_num(res_v[0])}.",
            f"Multiply y-component: {fmt_num(scalar_k)} × ({fmt_num(a_vec[1])}) = {fmt_num(res_v[1])}.",
            (f"Multiply z-component: {fmt_num(scalar_k)} × ({fmt_num(a_vec[2])}) = {fmt_num(res_v[2])}." if dimension == "3D" else f"Combine into scaled vector: kA = ({fmt_num(res_v[0])}, {fmt_num(res_v[1])})."),
            f"Geometric check: kA lies on the same line as A with length |k| × |A| = {mag_r:.4f} ({dir_note})."
        ]
        pdf_lines = [
            f"Formula: k * A = (k * a_i)",
            f"Result: {fmt_num(scalar_k)} * A = ({', '.join(fmt_num(x) for x in res_v)})",
            f"New Magnitude |kA| = {mag_r:.4f} ({dir_note})",
            interp_text
        ]

    elif operation == "Dot Product":
        formula_tex = rf"\mathbf{{A}} \cdot \mathbf{{B}} = {sym_dot}"
        terms = " + ".join(f"({fmt_num(x)})({fmt_num(y)})" for x, y in zip(a_vec, b_vec))
        prods = " + ".join(f"({fmt_num(x*y)})" for x, y in zip(a_vec, b_vec))
        num_tex = rf"\mathbf{{A}} \cdot \mathbf{{B}} = {terms} = {prods} = {fmt_num(dot_ab)}"
        result_tex = rf"\mathbf{{A}} \cdot \mathbf{{B}} = {fmt_num(dot_ab)}"
        rel = "orthogonal (90°)" if abs(dot_ab) < 1e-9 else ("acute angle (< 90°)" if dot_ab > 0 else "obtuse angle (> 90°)")
        interp_text = f"The dot product is a scalar ({fmt_num(dot_ab)}). Because it is {'zero' if abs(dot_ab)<1e-9 else ('positive' if dot_ab>0 else 'negative')}, Vectors A and B form an {rel}."
        explain_steps = [
            f"Write A = ({', '.join(fmt_num(x) for x in a_vec)}) and B = ({', '.join(fmt_num(x) for x in b_vec)}).",
            f"Multiply matching x-components: {fmt_num(a_vec[0])} × {fmt_num(b_vec[0])} = {fmt_num(a_vec[0]*b_vec[0])}.",
            f"Multiply matching y-components: {fmt_num(a_vec[1])} × {fmt_num(b_vec[1])} = {fmt_num(a_vec[1]*b_vec[1])}.",
            f"Sum all products together to get the scalar: {fmt_num(dot_ab)}.",
            f"Geometric check: sign of A · B indicates the angle type ({rel})."
        ]
        pdf_lines = [
            f"Formula: A . B = sum(a_i * b_i)",
            f"Result: A . B = {fmt_num(dot_ab)}",
            interp_text
        ]

    elif operation == "Cross Product":
        res_v = np.cross(a_vec, b_vec)
        mag_r = float(np.linalg.norm(res_v))
        formula_tex = r"\mathbf{A} \times \mathbf{B} = \begin{pmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{pmatrix}"
        num_tex = (
            rf"\mathbf{{A}} \times \mathbf{{B}} = \begin{{pmatrix}} "
            rf"({fmt_num(ay_val)})({fmt_num(bz_val)}) - ({fmt_num(az_val)})({fmt_num(by_val)}) \\ "
            rf"({fmt_num(az_val)})({fmt_num(bx_val)}) - ({fmt_num(ax_val)})({fmt_num(bz_val)}) \\ "
            rf"({fmt_num(ax_val)})({fmt_num(by_val)}) - ({fmt_num(ay_val)})({fmt_num(bx_val)}) "
            rf"\end{{pmatrix}} = {col_tex(res_v)}"
        )
        result_tex = rf"\mathbf{{A}} \times \mathbf{{B}} = {col_tex(res_v)}"
        interp_text = f"The cross product is perpendicular to both A and B (right-hand rule). Its magnitude |A × B| = {mag_r:.4f} equals the area of the parallelogram spanned by A and B."
        explain_steps = [
            f"Write A = ({fmt_num(ax_val)}, {fmt_num(ay_val)}, {fmt_num(az_val)}) and B = ({fmt_num(bx_val)}, {fmt_num(by_val)}, {fmt_num(bz_val)}).",
            f"x-component: ({fmt_num(ay_val)})({fmt_num(bz_val)}) - ({fmt_num(az_val)})({fmt_num(by_val)}) = {fmt_num(res_v[0])}.",
            f"y-component: ({fmt_num(az_val)})({fmt_num(bx_val)}) - ({fmt_num(ax_val)})({fmt_num(bz_val)}) = {fmt_num(res_v[1])}.",
            f"z-component: ({fmt_num(ax_val)})({fmt_num(by_val)}) - ({fmt_num(ay_val)})({fmt_num(bx_val)}) = {fmt_num(res_v[2])}.",
            f"Geometric check: area of the parallelogram = |A × B| = {mag_r:.4f}."
        ]
        pdf_lines = [
            "Formula: A x B = (a2b3 - a3b2, a3b1 - a1b3, a1b2 - a2b1)",
            f"Result: A x B = ({', '.join(fmt_num(x) for x in res_v)})",
            f"Parallelogram area |A x B| = {mag_r:.4f}",
            interp_text
        ]

    elif operation == "Vector Magnitude":
        formula_tex = rf"|\mathbf{{A}}| = {sym_mag}"
        sq_a = " + ".join(f"({fmt_num(x)})^2" for x in a_vec)
        sq_b = " + ".join(f"({fmt_num(x)})^2" for x in b_vec)
        num_tex = rf"|\mathbf{{A}}| = \sqrt{{{sq_a}}} = \sqrt{{{fmt_num(mag_a**2)}}} \approx {mag_a:.4f}, \quad |\mathbf{{B}}| = \sqrt{{{sq_b}}} = \sqrt{{{fmt_num(mag_b**2)}}} \approx {mag_b:.4f}"
        result_tex = rf"|\mathbf{{A}}| = {mag_a:.4f}, \qquad |\mathbf{{B}}| = {mag_b:.4f}"
        interp_text = f"Vector magnitude measures the straight-line Euclidean distance from the origin (0, 0) to the tip of each vector. Here, |A| = {mag_a:.4f} and |B| = {mag_b:.4f}."
        explain_steps = [
            f"Write components: A = ({', '.join(fmt_num(x) for x in a_vec)}) and B = ({', '.join(fmt_num(x) for x in b_vec)}).",
            f"Square each component of A and sum them: {mag_a**2:.2f}.",
            f"Take the square root to get |A| = {mag_a:.4f}.",
            f"Repeat for B: sum of squares = {mag_b**2:.2f}, so |B| = {mag_b:.4f}.",
            "Geometric check: this applies the Pythagorean theorem in coordinate space."
        ]
        pdf_lines = [
            "Formula: |V| = sqrt(sum(v_i^2))",
            f"|A| = {mag_a:.4f}",
            f"|B| = {mag_b:.4f}",
            interp_text
        ]

    elif operation == "Angle Between Two Vectors":
        formula_tex = r"\theta = \arccos\!\left(\frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{A}|\,|\mathbf{B}|}\right)"
        if mag_a > 1e-12 and mag_b > 1e-12:
            cos_t = max(-1.0, min(1.0, dot_ab / (mag_a * mag_b)))
            theta_rad = math.acos(cos_t)
            theta_deg = math.degrees(theta_rad)
            num_tex = rf"\cos\theta = \frac{{{fmt_num(dot_ab)}}}{{{mag_a:.4f} \cdot {mag_b:.4f}}} = {cos_t:.4f} \implies \theta = \arccos({cos_t:.4f})"
            result_tex = rf"\theta = {theta_deg:.2f}^\circ \quad ({theta_rad:.4f}\text{{ rad}})"
            interp_text = f"The angle between A and B is {theta_deg:.2f}° ({theta_rad:.4f} radians). If θ = 90°, the vectors are perpendicular; if θ = 0°, they point in the same direction."
            explain_steps = [
                f"Compute the dot product: A · B = {fmt_num(dot_ab)}.",
                f"Compute the magnitudes: |A| = {mag_a:.4f} and |B| = {mag_b:.4f}.",
                f"Divide to find cos(θ): {dot_ab:.2f} / ({mag_a:.4f} × {mag_b:.4f}) = {cos_t:.4f}.",
                f"Apply inverse cosine (arccos): θ = {theta_deg:.2f}° ({theta_rad:.4f} rad).",
                f"Geometric check: since θ is {'90° (orthogonal)' if abs(theta_deg-90)<0.01 else ('< 90° (acute)' if theta_deg<90 else '> 90° (obtuse)')}, the angle matches the sign of A · B."
            ]
            pdf_lines = [
                "Formula: theta = arccos((A . B) / (|A| |B|))",
                f"cos(theta) = {cos_t:.4f}",
                f"Result: theta = {theta_deg:.2f} deg ({theta_rad:.4f} rad)",
                interp_text
            ]
        else:
            num_tex = r"\text{Cannot divide by zero (one vector has magnitude } 0\text{).}"
            result_tex = r"\theta = \text{undefined}"
            interp_text = "Angle between vectors is undefined when either Vector A or Vector B is the zero vector."
            explain_steps = ["Set both A and B to non-zero vectors to compute the angle."]
            pdf_lines = ["Angle undefined because one vector has magnitude 0."]

    elif operation == "Vector Projection":
        formula_tex = r"\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \left(\frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}, \quad \mathbf{A}_\perp = \mathbf{A} - \operatorname{proj}_{\mathbf{B}}(\mathbf{A})"
        b_sq = float(np.dot(b_vec, b_vec))
        if b_sq > 1e-12:
            sc = dot_ab / b_sq
            proj_v = sc * b_vec
            perp_v = a_vec - proj_v
            num_tex = rf"\operatorname{{proj}}_{{\mathbf{{B}}}}(\mathbf{{A}}) = \frac{{{fmt_num(dot_ab)}}}{{{fmt_num(b_sq)}}} {col_tex(b_vec)} = {sc:.4f} {col_tex(b_vec)} = {col_tex(proj_v)}"
            result_tex = rf"\operatorname{{proj}}_{{\mathbf{{B}}}}(\mathbf{{A}}) = {col_tex(proj_v)}"
            interp_text = f"The projection casts the 'shadow' of Vector A orthogonally onto the line of Vector B, landing at ({', '.join(fmt_num(x) for x in proj_v)}) with scalar factor {sc:.4f}."
            explain_steps = [
                f"Write the vectors by components: A = ({', '.join(fmt_num(x) for x in a_vec)}) and B = ({', '.join(fmt_num(x) for x in b_vec)}).",
                f"Dot product: A · B = {fmt_num(dot_ab)}.",
                f"Squared length of B: |B|² = {fmt_num(b_sq)}.",
                f"Scale factor: (A · B) / |B|² = {fmt_num(dot_ab)} / {fmt_num(b_sq)} = {sc:.4f}.",
                f"Projection: {sc:.4f} × B = ({', '.join(f'{x:.2f}' for x in proj_v)}).",
                f"Perpendicular part: A - proj = ({', '.join(fmt_num(x) for x in a_vec)}) - ({', '.join(f'{x:.2f}' for x in proj_v)}) = ({', '.join(f'{x:.2f}' for x in perp_v)}).",
                "Check: proj · A⊥ = 0, so the two parts are perpendicular and add back up to A."
            ]
            pdf_lines = [
                "Formula: proj_B(A) = ((A . B) / |B|^2) * B, A_perp = A - proj_B(A)",
                f"Scale factor = {sc:.4f}",
                f"Projection: proj_B(A) = ({', '.join(f'{x:.4f}' for x in proj_v)})",
                f"Perpendicular part: A_perp = ({', '.join(f'{x:.4f}' for x in perp_v)})",
                interp_text
            ]
        else:
            num_tex = r"\text{Cannot project onto the zero vector }\mathbf{B}."
            result_tex = r"\operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \text{undefined}"
            interp_text = "Projection requires Vector B to be non-zero."
            explain_steps = ["Set Vector B to a non-zero vector to compute the projection."]
            pdf_lines = ["Projection undefined because Vector B is zero."]

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        tab_calc, tab_matrix = st.tabs(["🔢 Calculation (4 Steps)", "📐 Coordinate Matrix"])

        with tab_calc:
            st.markdown(f'<div class="card-title">{operation}: Calculation</div>', unsafe_allow_html=True)

            st.markdown('<div class="calc-step-label"><span class="calc-step-num">1</span> Formula</div>', unsafe_allow_html=True)
            st.latex(formula_tex)

            st.markdown('<div class="calc-step-label"><span class="calc-step-num">2</span> Numerical Calculation</div>', unsafe_allow_html=True)
            st.latex(num_tex)

            st.markdown('<div class="calc-step-label"><span class="calc-step-num">3</span> Result</div>', unsafe_allow_html=True)
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.latex(result_tex)
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown('<div class="calc-step-label"><span class="calc-step-num">4</span> Interpretation</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="interp-box">{interp_text}</div>', unsafe_allow_html=True)

            st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
            st.markdown('<div class="go-further-title">Go further</div>', unsafe_allow_html=True)

            with st.expander("Explain this calculation step by step"):
                st.latex(formula_tex)
                for idx, step in enumerate(explain_steps, 1):
                    st.markdown(f"**{idx}.** {step}")

            st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
            pdf_col1, pdf_col2 = st.columns([1.2, 2.5])
            with pdf_col1:
                if st.button("📄 Generate PDF Report", key="btn_gen_pdf"):
                    formula_plain = pdf_lines[0].replace("Formula: ", "") if pdf_lines else ""
                    result_plain = [l for l in pdf_lines[1:-1]] if len(pdf_lines) > 2 else pdf_lines
                    pdf_bytes, pdf_err = generate_vector_pdf(
                        operation=operation,
                        dimension=dimension,
                        a_vec=a_vec,
                        b_vec=b_vec,
                        scalar_k=scalar_k,
                        formula_text=formula_plain,
                        explain_steps=explain_steps,
                        result_lines=result_plain,
                        interp_text=interp_text
                    )
                    if pdf_err:
                        st.warning(pdf_err)
                    else:
                        st.session_state["last_pdf_bytes"] = pdf_bytes
                        st.session_state["last_pdf_name"] = f"{operation.replace(' ', '_')}_{dimension}.pdf"
            with pdf_col2:
                if "last_pdf_bytes" in st.session_state:
                    st.download_button(
                        label=f"⬇️ Download {st.session_state.get('last_pdf_name', 'report.pdf')}",
                        data=st.session_state["last_pdf_bytes"],
                        file_name=st.session_state.get("last_pdf_name", "report.pdf"),
                        mime="application/pdf",
                        key="btn_dl_pdf"
                    )

        with tab_matrix:
            if dimension == "3D":
                df_vec = pd.DataFrame({
                    "Vector": ["Vector A", "Vector B"],
                    "x": [ax_val, bx_val],
                    "y": [ay_val, by_val],
                    "z": [az_val, bz_val]
                })
            else:
                df_vec = pd.DataFrame({
                    "Vector": ["Vector A", "Vector B"],
                    "x": [ax_val, bx_val],
                    "y": [ay_val, by_val]
                })
            st.table(df_vec)

    render_footer()

elif current_page == "transform":
    st.markdown('<div class="top-banner smooth-fade"></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="smooth-fade">'
        f'<div style="font-size:0.95rem; font-style:italic; color:{accent_color}; font-weight:600; margin-bottom:2px;">Transform the plane.</div>'
        f'<h1 style="font-weight:900; color:{text_primary}; margin-bottom:4px;">🔄 GEOMETRIC TRANSFORMATIONS</h1>'
        f'<p style="color:{text_secondary}; margin-bottom:20px;">Upload an image, pick a transformation and tune its parameters. Each pixel is moved by a matrix, and the matrix is shown next to the result.</p>'
        f'</div>',
        unsafe_allow_html=True
    )

    def reset_transform_params():
        st.session_state["tf_type"] = "Rotation"
        st.session_state["tf_angle"] = 30
        st.session_state["tf_sx"] = 1.2
        st.session_state["tf_sy"] = 1.2
        st.session_state["tf_ref"] = "Horizontal (flip over x-axis)"
        st.session_state["tf_shx"] = 0.3
        st.session_state["tf_shy"] = 0.0
        st.session_state["tf_tx"] = 40
        st.session_state["tf_ty"] = -20

    with st.container(border=True):
        c1, c2, c3 = st.columns([1.2, 1.1, 1.1], gap="large")

        with c1:
            st.markdown('<div class="card-title">1. Image</div>', unsafe_allow_html=True)
            uploaded_file = st.file_uploader(
                "Upload a PNG, JPG or JPEG image",
                type=["png", "jpg", "jpeg"],
                key="tf_uploader"
            )
            if uploaded_file is not None:
                orig_img = Image.open(uploaded_file).convert("RGBA")
                st.caption(f"Loaded: {uploaded_file.name}")
            else:
                orig_img = create_demo_image()
                st.caption("No file uploaded yet, so the demonstration image is used.")

        with c2:
            st.markdown('<div class="card-title">2. Transformation</div>', unsafe_allow_html=True)
            tf_type = st.selectbox(
                "Choose transformation",
                ["Rotation", "Scaling", "Reflection", "Shear", "Translation"],
                key="tf_type"
            )
            st.caption("Click the box above to open the list of five transformations.")
            st.button("Reset all", on_click=reset_transform_params, key="btn_tf_reset")

        with c3:
            st.markdown('<div class="card-title">3. Parameters</div>', unsafe_allow_html=True)
            w, h = orig_img.size
            cx, cy = w / 2.0, h / 2.0
            bg_fill = (15, 23, 42, 255) if is_dark else (255, 255, 255, 255)

            if tf_type == "Rotation":
                angle = st.slider("Rotation angle (degrees)", -180, 180, 30, key="tf_angle")
                theta = math.radians(angle)
                cos_t, sin_t = math.cos(theta), math.sin(theta)
                M_homog = np.array([
                    [cos_t, -sin_t, 0.0],
                    [sin_t,  cos_t, 0.0],
                    [0.0,    0.0,   1.0]
                ])
                inv_a, inv_b = cos_t, -sin_t
                inv_d, inv_e = sin_t, cos_t
                c_off = cx - inv_a * cx - inv_b * cy
                f_off = cy - inv_d * cx - inv_e * cy
                transformed_img = orig_img.transform(
                    (w, h), Image.AFFINE, (inv_a, inv_b, c_off, inv_d, inv_e, f_off),
                    resample=Image.BICUBIC, fillcolor=bg_fill
                )
                param_rows = [{"Parameter": "Rotation angle θ", "Value": f"{angle}°"}]
                sym_tex = r"R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}"
                mat2_tex = rf"R({angle}^\circ) = \begin{{pmatrix}} {cos_t:.4f} & {-sin_t:.4f} \\ {sin_t:.4f} & {cos_t:.4f} \end{{pmatrix}}"
                tf_note = f"Rotates every pixel counter-clockwise by {angle}° around the image center."

            elif tf_type == "Scaling":
                sx = st.slider("Scale X (sx)", 0.2, 2.5, 1.2, 0.1, key="tf_sx")
                sy = st.slider("Scale Y (sy)", 0.2, 2.5, 1.2, 0.1, key="tf_sy")
                M_homog = np.array([
                    [sx,  0.0, 0.0],
                    [0.0, sy,  0.0],
                    [0.0, 0.0, 1.0]
                ])
                inv_a, inv_b = 1.0 / sx, 0.0
                inv_d, inv_e = 0.0, 1.0 / sy
                c_off = cx - inv_a * cx
                f_off = cy - inv_e * cy
                transformed_img = orig_img.transform(
                    (w, h), Image.AFFINE, (inv_a, inv_b, c_off, inv_d, inv_e, f_off),
                    resample=Image.BICUBIC, fillcolor=bg_fill
                )
                param_rows = [
                    {"Parameter": "Scale X (sx)", "Value": f"{sx:.2f}"},
                    {"Parameter": "Scale Y (sy)", "Value": f"{sy:.2f}"}
                ]
                sym_tex = r"S(s_x, s_y) = \begin{pmatrix} s_x & 0 \\ 0 & s_y \end{pmatrix}"
                mat2_tex = rf"S({sx:.1f}, {sy:.1f}) = \begin{{pmatrix}} {sx:.2f} & 0 \\ 0 & {sy:.2f} \end{{pmatrix}}"
                tf_note = f"Scales the image by {sx:.1f}× horizontally and {sy:.1f}× vertically."

            elif tf_type == "Reflection":
                ref_mode = st.selectbox(
                    "Mirror axis",
                    ["Horizontal (flip over x-axis)", "Vertical (flip over y-axis)"],
                    key="tf_ref"
                )
                if "Horizontal" in ref_mode:
                    transformed_img = orig_img.transpose(Image.FLIP_TOP_BOTTOM)
                    M_homog = np.array([[1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0]])
                    sym_tex = r"M_x = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}"
                    mat2_tex = r"M_x = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}"
                    tf_note = "Flips the image vertically across the horizontal x-axis."
                else:
                    transformed_img = orig_img.transpose(Image.FLIP_LEFT_RIGHT)
                    M_homog = np.array([[-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
                    sym_tex = r"M_y = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}"
                    mat2_tex = r"M_y = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}"
                    tf_note = "Flips the image horizontally across the vertical y-axis."
                param_rows = [{"Parameter": "Mirror axis", "Value": ref_mode}]

            elif tf_type == "Shear":
                shx = st.slider("Horizontal Shear (shx)", -1.0, 1.0, 0.3, 0.05, key="tf_shx")
                shy = st.slider("Vertical Shear (shy)", -1.0, 1.0, 0.0, 0.05, key="tf_shy")
                M_homog = np.array([
                    [1.0, shx, 0.0],
                    [shy, 1.0, 0.0],
                    [0.0, 0.0, 1.0]
                ])
                det = 1.0 - shx * shy
                if abs(det) < 1e-6:
                    transformed_img = orig_img.copy()
                    tf_note = "Shear matrix is singular (det = 0); cannot invert."
                else:
                    inv_a, inv_b = 1.0 / det, -shx / det
                    inv_d, inv_e = -shy / det, 1.0 / det
                    c_off = cx - inv_a * cx - inv_b * cy
                    f_off = cy - inv_d * cx - inv_e * cy
                    transformed_img = orig_img.transform(
                        (w, h), Image.AFFINE, (inv_a, inv_b, c_off, inv_d, inv_e, f_off),
                        resample=Image.BICUBIC, fillcolor=bg_fill
                    )
                    tf_note = f"Slants the image with horizontal shear {shx:.2f} and vertical shear {shy:.2f}."
                param_rows = [
                    {"Parameter": "Shear X (shx)", "Value": f"{shx:.2f}"},
                    {"Parameter": "Shear Y (shy)", "Value": f"{shy:.2f}"}
                ]
                sym_tex = r"H = \begin{pmatrix} 1 & sh_x \\ sh_y & 1 \end{pmatrix}"
                mat2_tex = rf"H = \begin{{pmatrix}} 1 & {shx:.2f} \\ {shy:.2f} & 1 \end{{pmatrix}}"

            elif tf_type == "Translation":
                tx = st.slider("Shift X (px)", -200, 200, 40, 5, key="tf_tx")
                ty = st.slider("Shift Y (px)", -200, 200, -20, 5, key="tf_ty")
                M_homog = np.array([
                    [1.0, 0.0, float(tx)],
                    [0.0, 1.0, float(ty)],
                    [0.0, 0.0, 1.0]
                ])
                transformed_img = orig_img.transform(
                    (w, h), Image.AFFINE, (1.0, 0.0, -tx, 0.0, 1.0, -ty),
                    resample=Image.BICUBIC, fillcolor=bg_fill
                )
                param_rows = [
                    {"Parameter": "Shift X (tx)", "Value": f"{tx} px"},
                    {"Parameter": "Shift Y (ty)", "Value": f"{ty} px"}
                ]
                sym_tex = r"T = \begin{pmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{pmatrix}"
                mat2_tex = rf"T = \begin{{pmatrix}} 1 & 0 & {tx} \\ 0 & 1 & {ty} \\ 0 & 0 & 1 \end{{pmatrix}}"
                tf_note = f"Shifts every pixel by ({tx} px, {ty} px) using homogeneous coordinates."

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        h_left, h_right = st.columns([3, 1.2])
        with h_left:
            st.markdown(f'<div class="card-title">{tf_type}</div>', unsafe_allow_html=True)
            st.caption(tf_note)
        with h_right:
            buf = io.BytesIO()
            transformed_img.save(buf, format="PNG")
            st.download_button(
                label="⬇️ Download result (PNG)",
                data=buf.getvalue(),
                file_name=f"transformed_{tf_type.lower()}.png",
                mime="image/png",
                key="btn_dl_tf_png"
            )

        st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
        img_c1, img_c2 = st.columns(2, gap="large")
        with img_c1:
            st.markdown(f'<div style="font-weight:800; color:{text_primary}; margin-bottom:8px;">Original ({w} × {h} px)</div>', unsafe_allow_html=True)
            st.image(orig_img, use_container_width=True)
        with img_c2:
            st.markdown(f'<div style="font-weight:800; color:{text_primary}; margin-bottom:8px;">Transformed ({w} × {h} px)</div>', unsafe_allow_html=True)
            st.image(transformed_img, use_container_width=True)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        pm_col1, pm_col2 = st.columns([1, 2.2], gap="large")
        with pm_col1:
            st.markdown('<div class="card-title">Parameters</div>', unsafe_allow_html=True)
            st.table(pd.DataFrame(param_rows))

        with pm_col2:
            st.markdown('<div class="card-title">Transformation matrix</div>', unsafe_allow_html=True)
            st.latex(sym_tex)
            st.latex(mat2_tex)
            homog_tex = (
                rf"M_{{\text{{homog.}}}} = \begin{{pmatrix}} "
                rf"{M_homog[0,0]:.4g} & {M_homog[0,1]:.4g} & {M_homog[0,2]:.4g} \\ "
                rf"{M_homog[1,0]:.4g} & {M_homog[1,1]:.4g} & {M_homog[1,2]:.4g} \\ "
                rf"0 & 0 & 1 \end{{pmatrix}} "
                rf"\qquad \begin{{pmatrix}} x' \\ y' \\ 1 \end{{pmatrix}} = M_{{\text{{homog.}}}} \begin{{pmatrix}} x \\ y \\ 1 \end{{pmatrix}}"
            )
            st.latex(homog_tex)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    corners = [
        ("Bottom-left",  -w / 2.0, -h / 2.0),
        ("Bottom-right",  w / 2.0, -h / 2.0),
        ("Top-right",     w / 2.0,  h / 2.0),
        ("Top-left",     -w / 2.0,  h / 2.0),
    ]
    orig_pts = []
    trans_pts = []
    corner_rows = []
    for label, ox, oy in corners:
        res_pt = M_homog @ np.array([ox, oy, 1.0])
        orig_pts.append((ox, oy))
        trans_pts.append((float(res_pt[0]), float(res_pt[1])))
        corner_rows.append({
            "Corner": label,
            "Original (x, y)": f"({ox:.1f}, {oy:.1f})",
            "Transformed (x', y')": f"({res_pt[0]:.2f}, {res_pt[1]:.2f})"
        })

    cc_col1, cc_col2 = st.columns([1.05, 1.35], gap="large")

    with cc_col1:
        with st.container(border=True):
            st.markdown('<div class="card-title">Corner coordinates</div>', unsafe_allow_html=True)
            st.table(pd.DataFrame(corner_rows))

    with cc_col2:
        with st.container(border=True):
            st.markdown(
                f'<div class="interp-box" style="height:100%;">'
                f'<div style="font-weight:800; color:{text_primary}; font-size:0.98rem; margin-bottom:8px;">Why homogeneous coordinates?</div>'
                f'Rotation, scaling, reflection and shearing are <i>linear</i>: a 2 × 2 matrix maps (x, y) to (x\', y\') and always keeps the origin fixed. '
                f'Translation moves the origin, so no 2 × 2 matrix can represent it. Writing each point as (x, y, 1) lets a 3 × 3 matrix do it, '
                f'with Tx and Ty in the last column. <b>RAG Matrix Pro</b> uses 3 × 3 matrices for every transformation, so they all apply (and combine) the same way.'
                f'<br><br>'
                f'Coordinates are centred on the image: x points right, y points up, and positive angles turn counter-clockwise.'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown('<div class="card-title">Coordinate-plane view</div>', unsafe_allow_html=True)

        ox_closed = [p[0] for p in orig_pts] + [orig_pts[0][0]]
        oy_closed = [p[1] for p in orig_pts] + [orig_pts[0][1]]
        tx_closed = [p[0] for p in trans_pts] + [trans_pts[0][0]]
        ty_closed = [p[1] for p in trans_pts] + [trans_pts[0][1]]

        fig_plane = go.Figure()

        # Original frame (dashed)
        fig_plane.add_trace(go.Scatter(
            x=ox_closed,
            y=oy_closed,
            mode="lines+markers",
            line=dict(color=col_vec_b, width=2.2, dash="dash"),
            marker=dict(size=6, color=col_vec_b),
            name="Original frame"
        ))

        fig_plane.add_trace(go.Scatter(
            x=tx_closed,
            y=ty_closed,
            mode="lines+markers",
            fill="toself",
            fillcolor=fill_para,
            line=dict(color=col_vec_a, width=2.6),
            marker=dict(size=7, color=col_vec_a),
            name="Transformed frame"
        ))

        all_px = ox_closed + tx_closed
        all_py = oy_closed + ty_closed
        pad_x = max(60.0, (max(all_px) - min(all_px)) * 0.18)
        pad_y = max(60.0, (max(all_py) - min(all_py)) * 0.18)

        fig_plane.update_layout(
            xaxis=dict(
                title=dict(text="x (px, origin at image centre)", font=dict(color=text_primary, size=12)),
                range=[min(all_px) - pad_x, max(all_px) + pad_x],
                showgrid=True, gridcolor=plot_grid,
                zeroline=True, zerolinecolor=plot_zero, zerolinewidth=1.5,
                tickfont=dict(color=text_secondary)
            ),
            yaxis=dict(
                title=dict(text="y (px, up)", font=dict(color=text_primary, size=12)),
                range=[min(all_py) - pad_y, max(all_py) + pad_y],
                scaleanchor="x", scaleratio=1,
                showgrid=True, gridcolor=plot_grid,
                zeroline=True, zerolinecolor=plot_zero, zerolinewidth=1.5,
                tickfont=dict(color=text_secondary)
            ),
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="top",
                y=-0.2,
                xanchor="left",
                x=0,
                font=dict(color=text_primary, size=11)
            ),
            margin=dict(l=50, r=30, t=20, b=70),
            plot_bgcolor=plot_bg,
            paper_bgcolor="rgba(0,0,0,0)",
            height=420,
            hovermode="closest"
        )

        st.plotly_chart(fig_plane, use_container_width=True)

    render_footer()

elif current_page == "route":
    st.markdown('<div class="top-banner smooth-fade"></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="smooth-fade">'
        f'<h1 style="font-weight:900; color:{text_primary}; margin-bottom:4px;">🗺️ JAVA ISLAND ROUTE PLANNER</h1>'
        f'<p style="color:{text_secondary}; margin-bottom:20px;">Select Province → City/Regency → District for both Start and Destination across all 6 provinces in Java Island.</p>'
        f'</div>',
        unsafe_allow_html=True
    )

    JAVA_PROVINCES = {
        "Banten": {
            "id": "36",
            "regencies": {
                "Kota Serang": ["Serang", "Cipocok Jaya", "Kasemen", "Taktakan", "Curug", "Walantaka"],
                "Kota Tangerang": ["Tangerang", "Cipondoh", "Ciledug", "Karawaci", "Batuceper", "Benda"],
                "Kota Tangerang Selatan": ["Serpong", "BSD / Serpong Utara", "Ciputat", "Pamulang", "Pondok Aren", "Setu"],
                "Kota Cilegon": ["Cilegon", "Cibeber", "Citangkil", "Grogol", "Pulomerak"],
                "Kab. Tangerang": ["Cikupa", "Kelapa Dua", "Curug", "Balaraja", "Kosambi"],
            }
        },
        "DKI Jakarta": {
            "id": "31",
            "regencies": {
                "Jakarta Pusat": ["Gambir", "Menteng", "Tanah Abang", "Senen", "Kemayoran", "Cempaka Putih"],
                "Jakarta Selatan": ["Kebayoran Baru", "Tebet", "Setiabudi", "Cilandak", "Pasar Minggu", "Mampang Prapatan"],
                "Jakarta Barat": ["Grogol Petamburan", "Kebon Jeruk", "Cengkareng", "Kembangan", "Palmerah"],
                "Jakarta Timur": ["Cakung", "Jatinegara", "Duren Sawit", "Kramat Jati", "Matraman"],
                "Jakarta Utara": ["Kelapa Gading", "Penjaringan", "Tanjung Priok", "Pluit / Penjaringan", "Cilincing"],
            }
        },
        "Jawa Barat": {
            "id": "32",
            "regencies": {
                "Kota Bandung": ["Coblong", "Cicendo", "Sukajadi", "Buahbatu", "Antapani", "Lengkong"],
                "Kab. Bekasi": ["Cibitung", "Cikarang Barat", "Cikarang Utara", "Cikarang Selatan", "Tambun Selatan"],
                "Kota Bekasi": ["Bekasi Barat", "Bekasi Timur", "Bekasi Selatan", "Rawalumbu", "Pondok Gede"],
                "Kota Bogor": ["Bogor Tengah", "Bogor Selatan", "Bogor Utara", "Bogor Timur", "Tanah Sareal"],
                "Kota Depok": ["Beji", "Pancoran Mas", "Sukmajaya", "Cimanggis", "Sawangan"],
                "Kota Cirebon": ["Kejaksan", "Kesambi", "Lemahwungkuk", "Harjamukti", "Pekalipan"],
            }
        },
        "Jawa Tengah": {
            "id": "33",
            "regencies": {
                "Kota Semarang": ["Semarang Tengah", "Banyumanik", "Tembalang", "Pedurungan", "Candisari"],
                "Kota Surakarta (Solo)": ["Laweyan", "Serengan", "Pasar Kliwon", "Jebres", "Banjarsari"],
                "Kota Magelang": ["Magelang Tengah", "Magelang Utara", "Magelang Selatan"],
                "Kab. Banyumas": ["Purwokerto Timur", "Purwokerto Barat", "Purwokerto Selatan", "Baturraden"],
                "Kota Tegal": ["Tegal Barat", "Tegal Timur", "Tegal Selatan", "Margadana"],
            }
        },
        "DI Yogyakarta": {
            "id": "34",
            "regencies": {
                "Kota Yogyakarta": ["Gedong Tengen", "Danurejan", "Gondokusuman", "Umbulharjo", "Kraton", "Kotagede"],
                "Kab. Sleman": ["Depok", "Mlati", "Gamping", "Kalasan", "Ngaglik", "Prambanan"],
                "Kab. Bantul": ["Kasihan", "Sewon", "Banguntapan", "Bantul", "Piyungan"],
                "Kab. Kulon Progo": ["Wates", "Temon", "Sentolo", "Pengasih"],
                "Kab. Gunungkidul": ["Wonosari", "Playen", "Patuk", "Semanu"],
            }
        },
        "Jawa Timur": {
            "id": "35",
            "regencies": {
                "Kota Surabaya": ["Tegalsari", "Gubeng", "Wonokromo", "Rungkut", "Sukolilo", "Genteng"],
                "Kota Malang": ["Klojen", "Lowokwaru", "Blimbing", "Sukun", "Kedungkandang"],
                "Kab. Sidoarjo": ["Sidoarjo", "Waru", "Taman", "Candi", "Gedangan"],
                "Kota Kediri": ["Kota", "Mojoroto", "Pesantren"],
                "Kab. Banyuwangi": ["Banyuwangi", "Kalipuro", "Rogojampi", "Genteng", "Kabat"],
            }
        }
    }

    @st.cache_data(ttl=86400, show_spinner=False)
    def fetch_regencies(prov_id, prov_name):
        try:
            url = f"https://www.emsifa.com/api-wilayah-indonesia/api/regencies/{prov_id}.json"
            r = requests.get(url, timeout=4)
            if r.status_code == 200:
                return {item["name"].title(): item["id"] for item in r.json()}
        except Exception:
            pass
        return {k: None for k in JAVA_PROVINCES[prov_name]["regencies"].keys()}

    @st.cache_data(ttl=86400, show_spinner=False)
    def fetch_districts(reg_id, prov_name, reg_name):
        if reg_id:
            try:
                url = f"https://www.emsifa.com/api-wilayah-indonesia/api/districts/{reg_id}.json"
                r = requests.get(url, timeout=4)
                if r.status_code == 200:
                    return [item["name"].title() for item in r.json()]
            except Exception:
                pass
        return JAVA_PROVINCES[prov_name]["regencies"].get(reg_name, ["Pusat Kota"])

    @st.cache_data(ttl=86400, show_spinner=False)
    def geocode_place(district, regency, province):
        queries = [
            f"{district}, {regency}, {province}, Indonesia",
            f"{regency}, {province}, Indonesia",
            f"{province}, Indonesia"
        ]
        headers = {"User-Agent": "RAGMatrixProApp/1.0"}
        for q in queries:
            try:
                url = f"https://nominatim.openstreetmap.org/search?q={requests.utils.quote(q)}&format=json&limit=1"
                r = requests.get(url, headers=headers, timeout=5)
                if r.status_code == 200 and len(r.json()) > 0:
                    return (float(r.json()[0]["lat"]), float(r.json()[0]["lon"]))
            except Exception:
                continue
        return None

    col_ctrl, col_map = st.columns([1.05, 1.55], gap="large")

    with col_ctrl:
        with st.container(border=True):
            st.markdown('<div class="card-title">📍 Start Location</div>', unsafe_allow_html=True)
            start_prov = st.selectbox("Province", list(JAVA_PROVINCES.keys()), index=2, key="s_prov")
            s_reg_map = fetch_regencies(JAVA_PROVINCES[start_prov]["id"], start_prov)
            start_reg = st.selectbox("City / Regency", list(s_reg_map.keys()), key="s_reg")
            s_dist_list = fetch_districts(s_reg_map[start_reg], start_prov, start_reg)
            start_dist = st.selectbox("District (Kecamatan)", s_dist_list, key="s_dist")

        st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="card-title">🎯 Destination Location</div>', unsafe_allow_html=True)
            end_prov = st.selectbox("Province", list(JAVA_PROVINCES.keys()), index=4, key="e_prov")
            e_reg_map = fetch_regencies(JAVA_PROVINCES[end_prov]["id"], end_prov)
            end_reg = st.selectbox("City / Regency", list(e_reg_map.keys()), key="e_reg")
            e_dist_list = fetch_districts(e_reg_map[end_reg], end_prov, end_reg)
            end_dist = st.selectbox("District (Kecamatan)", e_dist_list, key="e_dist")

        st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
        find_btn = st.button("🔍 FIND ROUTES", key="btn_find_route")

    if find_btn:
        with st.spinner("Mencari koordinat dan rute tercepat..."):
            s_coord = geocode_place(start_dist, start_reg, start_prov)
            e_coord = geocode_place(end_dist, end_reg, end_prov)

            if s_coord and e_coord:
                route_coords = None
                dist_km = None
                dur_hr = None

                try:
                    url = f"http://router.project-osrm.org/route/v1/driving/{s_coord[1]},{s_coord[0]};{e_coord[1]},{e_coord[0]}?overview=full&geometries=geojson"
                    res = requests.get(url, timeout=8)
                    if res.status_code == 200 and "routes" in res.json() and len(res.json()["routes"]) > 0:
                        data = res.json()["routes"][0]
                        route_coords = [(lat, lon) for lon, lat in data["geometry"]["coordinates"]]
                        dist_km = data["distance"] / 1000
                        dur_hr = data["duration"] / 3600
                except Exception:
                    pass

                st.session_state.route_result = {
                    "s_coord": s_coord,
                    "e_coord": e_coord,
                    "s_label": f"{start_dist}, {start_reg} ({start_prov})",
                    "e_label": f"{end_dist}, {end_reg} ({end_prov})",
                    "coords": route_coords,
                    "dist_km": dist_km,
                    "dur_hr": dur_hr
                }
            else:
                st.error("Koordinat lokasi tidak ditemukan. Coba periksa koneksi internet atau pilih kecamatan lain.")

    with col_map:
        with st.container(border=True):
            st.markdown('<div class="card-title">🗺️ Interactive Java Map</div>', unsafe_allow_html=True)

            res_data = st.session_state.get("route_result", None)
            m = folium.Map(location=[-7.3, 110.2], zoom_start=7, tiles="OpenStreetMap")

            if is_dark:
                dark_map_css = """
                <style>
                    .leaflet-tile-pane {
                        filter: invert(100%) hue-rotate(180deg) brightness(88%) contrast(90%);
                    }
                    .leaflet-container {
                        background: #0F172A !important;
                    }
                </style>
                """
                m.get_root().header.add_child(folium.Element(dark_map_css))

            if res_data:
                s_c = res_data["s_coord"]
                e_c = res_data["e_coord"]

                folium.Marker(s_c, popup=res_data["s_label"], tooltip=f"Start: {res_data['s_label']}", icon=folium.Icon(color="green")).add_to(m)
                folium.Marker(e_c, popup=res_data["e_label"], tooltip=f"Dest: {res_data['e_label']}", icon=folium.Icon(color="red")).add_to(m)

                if res_data["coords"]:
                    folium.PolyLine(res_data["coords"], color=route_line_color, weight=5, opacity=0.92, tooltip="OSRM Driving Route").add_to(m)
                else:
                    folium.PolyLine([s_c, e_c], color=route_line_color, weight=4, dash_array="8", opacity=0.85, tooltip="Straight Line Estimate").add_to(m)

                m.fit_bounds([s_c, e_c], padding=(35, 35))

            st_folium(
                m,
                width=None,
                height=420,
                use_container_width=True,
                returned_objects=[],
                key=f"java_map_{'dark' if is_dark else 'light'}"
            )

            if res_data:
                st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
                mc1, mc2 = st.columns(2)
                with mc1:
                    dist_text = f"{res_data['dist_km']:.1f} km" if res_data["dist_km"] is not None else "N/A"
                    st.metric("Estimated Distance", dist_text)
                with mc2:
                    time_text = f"{res_data['dur_hr']:.1f} jam" if res_data["dur_hr"] is not None else "N/A"
                    st.metric("Estimated Travel Time", time_text)

                st.success(f"**Route:** {res_data['s_label']}  →  {res_data['e_label']}")

            legend_html = (
                f'<div style="font-size:0.82rem; margin-top:10px; color:{text_secondary};">'
                '🟢 <b>Start</b> &nbsp;|&nbsp; 🔴 <b>Destination</b> &nbsp;|&nbsp; '
                f'<span style="color:{route_line_color}; font-weight:700;">━━</span> <b>Selected Route</b>'
                '</div>'
            )
            st.markdown(legend_html, unsafe_allow_html=True)

    render_footer()