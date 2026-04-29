"""styles.py – injects custom CSS into Streamlit for NextAction."""

import streamlit as st


def inject_css():
    dark = st.session_state.get("dark_mode", False)

    # Dark mode color overrides
    if dark:
        bg_main       = "#0c1a22"
        bg_sidebar    = "#0a1520"
        bg_chat       = "#0e1f29"
        bg_card       = "rgba(255,255,255,0.04)"
        border_card   = "rgba(20,184,166,0.30)"
        text_main     = "rgba(255,255,255,0.88)"
        text_sub      = "rgba(255,255,255,0.45)"
        text_label    = "#2dd4bf"
        chip_bg       = "rgba(255,255,255,0.07)"
        chip_text     = "rgba(255,255,255,0.75)"
        chip_border   = "rgba(255,255,255,0.15)"
        why_bg        = "rgba(255,255,255,0.05)"
        input_bg      = "rgba(255,255,255,0.07)"
        input_text    = "rgba(255,255,255,0.85)"
        input_border  = "rgba(255,255,255,0.15)"
        divider       = "rgba(255,255,255,0.08)"
        research_bg   = "rgba(255,255,255,0.04)"
        thumb_bg      = "rgba(20,184,166,0.12)"
        logo_text_c   = "rgba(255,255,255,0.92)"
        tag_text_c    = "rgba(255,255,255,0.38)"
    else:
        bg_main       = "#f8fafc"
        bg_sidebar    = "#ffffff"
        bg_chat       = "#f8fafc"
        bg_card       = "#ffffff"
        border_card   = "#99f6e4"
        text_main     = "#1e293b"
        text_sub      = "#64748b"
        text_label    = "#0d9488"
        chip_bg       = "#f1f5f9"
        chip_text     = "#334155"
        chip_border   = "#e2e8f0"
        why_bg        = "#f1f5f9"
        input_bg      = "#ffffff"
        input_text    = "#334155"
        input_border  = "#e2e8f0"
        divider       = "#e2e8f0"
        research_bg   = "#f8fafc"
        thumb_bg      = "#ccfbf1"
        logo_text_c   = "#1e293b"
        tag_text_c    = "#94a3b8"

    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Global reset ── */
html, body, [class*="css"], .stApp {{
    font-family: 'DM Sans', sans-serif !important;
    background-color: {bg_main} !important;
    color: {text_main} !important;
}}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{
    padding-top: 1.2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1400px !important;
}}

/* ── Sidebar ── */
[data-testid="stSidebar"] > div:first-child {{
    background-color: {bg_sidebar} !important;
    border-right: 1px solid {divider} !important;
}}
[data-testid="stSidebar"] .block-container {{
    padding-top: 1.2rem !important;
}}

/* ── Sidebar section titles ── */
.sidebar-title {{
    font-family: 'Sora', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: {text_label};
    margin-bottom: 10px;
    margin-top: 4px;
}}

/* ── Radio buttons – make ALL options fully visible ── */
[data-testid="stSidebar"] [data-testid="stRadio"] label,
[data-testid="stSidebar"] [data-testid="stRadio"] div[data-testid="stMarkdownContainer"] p {{
    color: {chip_text} !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    opacity: 1 !important;
}}

/* Radio container layout */
[data-testid="stSidebar"] [data-testid="stRadio"] > div {{
    display: flex !important;
    flex-direction: column !important;
    gap: 4px !important;
}}

/* Each radio option pill */
[data-testid="stSidebar"] [data-testid="stRadio"] label {{
    background: {chip_bg} !important;
    border: 1.5px solid {chip_border} !important;
    border-radius: 10px !important;
    padding: 7px 12px !important;
    cursor: pointer !important;
    transition: all 0.15s !important;
    width: 100% !important;
    display: flex !important;
    align-items: center !important;
}}

/* Hide the ugly default radio circle */
[data-testid="stSidebar"] [data-testid="stRadio"] label span:first-child {{
    display: none !important;
}}

/* Selected radio pill */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {{
    background: #0d9488 !important;
    border-color: #0d9488 !important;
    color: white !important;
}}
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p,
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) div p {{
    color: white !important;
}}

/* Available Time: show horizontally in 2x2 grid */
[data-testid="stSidebar"] [data-testid="stRadio"]:nth-of-type(1) > div {{
    display: grid !important;
    grid-template-columns: 1fr 1fr !important;
    gap: 5px !important;
}}

/* Category: single column */
[data-testid="stSidebar"] [data-testid="stRadio"]:nth-of-type(2) > div {{
    display: flex !important;
    flex-direction: column !important;
    gap: 3px !important;
}}

/* ── Select slider (Energy) ── */
[data-testid="stSidebar"] [data-testid="stSlider"] {{
    padding: 4px 0 8px !important;
}}
[data-testid="stSidebar"] [data-testid="stSlider"] p {{
    color: {text_main} !important;
    font-size: 13px !important;
}}
.stSlider [data-baseweb="slider"] [data-testid="stTickBar"] {{
    color: {text_sub} !important;
}}

/* ── Text area ── */
[data-testid="stSidebar"] textarea {{
    background: {input_bg} !important;
    color: {input_text} !important;
    border: 1.5px solid {input_border} !important;
    border-radius: 10px !important;
    font-size: 13px !important;
    font-family: 'DM Sans', sans-serif !important;
}}
[data-testid="stSidebar"] textarea::placeholder {{
    color: {text_sub} !important;
    opacity: 0.7 !important;
}}

/* ── Header ── */
.na-header {{
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 0;
}}
.na-logo-icon {{
    width: 36px; height: 36px;
    border-radius: 10px;
    background: linear-gradient(135deg, #0d9488, #14b8a6);
    display: flex; align-items: center; justify-content: center;
    color: white;
    font-family: 'Sora', sans-serif;
    font-size: 17px; font-weight: 700;
    flex-shrink: 0;
}}
.na-logo-text {{
    font-family: 'Sora', sans-serif;
    font-size: 20px; font-weight: 700;
    letter-spacing: -0.02em;
    color: {logo_text_c};
    line-height: 1.15;
}}
.na-tagline {{
    font-size: 11px;
    color: {tag_text_c};
    font-weight: 300;
    margin-top: 1px;
}}
.na-divider {{
    border: none;
    border-top: 1px solid {divider};
    margin: 6px 0 14px;
}}

/* ── Chat bubbles ── */
.msg-row-user {{
    display: flex;
    justify-content: flex-end;
    margin: 10px 0;
}}
.bubble-user {{
    background: #0d9488;
    color: white;
    padding: 11px 16px;
    border-radius: 18px 18px 4px 18px;
    max-width: 65%;
    font-size: 14px; line-height: 1.5;
    box-shadow: 0 2px 10px rgba(13,148,136,.25);
}}

/* ── AI label ── */
.ai-label-row {{
    display: flex; align-items: center; gap: 6px;
    font-size: 10.5px; font-weight: 600;
    letter-spacing: 0.08em; text-transform: uppercase;
    color: #14b8a6;
    margin: 14px 0 8px;
}}
.ai-dot {{
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #14b8a6;
    display: inline-block;
}}

/* ── Action card ── */
.action-card {{
    background: {bg_card};
    border: 1.5px solid {border_card};
    border-radius: 14px;
    padding: 16px 16px 16px 22px;
    position: relative;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    margin-bottom: 10px;
}}
.action-card::before {{
    content: '';
    position: absolute; left: 0; top: 0; bottom: 0; width: 4px;
    background: linear-gradient(to bottom, #0d9488, #14b8a6);
    border-radius: 14px 0 0 14px;
}}
.action-card-label {{
    font-family: 'Sora', sans-serif;
    font-size: 10px; font-weight: 700;
    letter-spacing: 0.12em; text-transform: uppercase;
    color: #0d9488; margin-bottom: 8px;
}}
.action-card-text {{
    font-size: 15px; font-weight: 500;
    line-height: 1.6; color: {text_main};
}}

/* ── Why box ── */
.why-box {{
    background: {why_bg};
    border-radius: 10px;
    padding: 11px 14px;
    font-size: 12.5px; color: {text_sub};
    line-height: 1.55; margin-bottom: 12px;
}}
.why-box b {{ color: {text_main}; font-weight: 600; }}

/* ── Streamlit buttons ── */
.stButton > button {{
    border-radius: 9px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    color: {text_main} !important;
    background: {chip_bg} !important;
    border: 1.5px solid {chip_border} !important;
    transition: all .15s !important;
}}
.stButton > button[kind="primary"] {{
    background: #0d9488 !important;
    border-color: #0d9488 !important;
    color: white !important;
    box-shadow: 0 2px 10px rgba(13,148,136,.3) !important;
}}
.stButton > button[kind="primary"]:hover {{
    background: #0f766e !important;
}}

/* Clear chat button */
[data-testid="stSidebar"] .stButton > button {{
    background: {chip_bg} !important;
    border: 1.5px solid {chip_border} !important;
    color: {text_sub} !important;
    border-radius: 9px !important;
}}

/* ── Chat text input ── */
.stTextInput > div > div > input {{
    border-radius: 24px !important;
    border: 1.5px solid {input_border} !important;
    padding: 10px 18px !important;
    font-size: 14px !important;
    font-family: 'DM Sans', sans-serif !important;
    background: {input_bg} !important;
    color: {input_text} !important;
    box-shadow: 0 1px 4px rgba(0,0,0,.05) !important;
}}
.stTextInput > div > div > input:focus {{
    border-color: #14b8a6 !important;
    box-shadow: 0 0 0 3px rgba(20,184,166,.15) !important;
    outline: none !important;
}}
.stTextInput > div > div > input::placeholder {{
    color: {text_sub} !important;
    opacity: 0.7 !important;
}}

/* ── Form submit button (send ↑) ── */
[data-testid="stForm"] .stButton > button {{
    border-radius: 50% !important;
    width: 46px !important;
    height: 46px !important;
    padding: 0 !important;
    background: #0d9488 !important;
    border-color: #0d9488 !important;
    color: white !important;
    font-size: 20px !important;
    box-shadow: 0 2px 10px rgba(13,148,136,.35) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}}

/* ── Research panel ── */
.panel-title {{
    font-family: 'Sora', sans-serif;
    font-size: 11px; font-weight: 700;
    letter-spacing: 0.13em; text-transform: uppercase;
    color: {text_label}; margin-bottom: 12px;
}}
.research-sub {{
    font-size: 9.5px; font-weight: 700;
    letter-spacing: 0.1em; text-transform: uppercase;
    color: {text_sub}; margin-bottom: 7px;
    font-family: 'Sora', sans-serif;
}}
.search-chip {{
    background: {research_bg};
    border: 1px solid {chip_border};
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 11.5px; color: {chip_text};
    margin-bottom: 5px; line-height: 1.45;
    cursor: pointer;
}}
.img-thumb {{
    background: {thumb_bg};
    border-radius: 10px; height: 72px;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    margin-bottom: 4px; font-size: 26px;
}}
.img-caption {{
    font-size: 10.5px; color: {text_sub};
    line-height: 1.35; margin-bottom: 10px;
}}
.research-empty {{
    font-size: 12px; color: {text_sub};
    line-height: 1.6; font-style: italic;
    padding: 12px;
    background: {research_bg};
    border: 1px solid {chip_border};
    border-radius: 10px;
}}

/* ── Horizontal rule ── */
hr {{
    border-color: {divider} !important;
}}

/* ── Spinner ── */
.stSpinner > div {{ border-top-color: #0d9488 !important; }}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 5px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: {chip_border}; border-radius: 99px; }}
</style>
""", unsafe_allow_html=True)